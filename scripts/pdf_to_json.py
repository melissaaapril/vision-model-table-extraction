import os
import json
import base64
import logging
from pathlib import Path
from typing import Dict, List, Any, Optional
import fitz  # PyMuPDF
from PIL import Image, ImageEnhance, ImageFilter
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()
import os

# logging 
# can be removed after, used to see what was goin wrong
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

'''
class to extract table 
'''
class TableExtractor:
    def __init__(self, api_key: str):
        # initialize with openai key
        self.client = OpenAI(api_key=api_key)
        
    # convert pdf to an image
    def pdf_to_image(self, pdf_path: str, page_number: int = 0, dpi: int = 300) -> str:
        logger.info(f"\nconvertung page {page_number} to image")
        try:
            # open pdf and convert page to image
            pdf_document = fitz.open(pdf_path)
            page = pdf_document[page_number]
            
            # create high res image
            '''
            72 and 300 are usually default but these can be adjusted. 400 is very high, but 
            your choice is all depending on desired quality
            '''
            mat = fitz.Matrix(dpi/72, dpi/72)
            pix = page.get_pixmap(matrix=mat)
            img_data = pix.tobytes("png")
            
            # save as temp png while you enhance
            temp_path = "temp_page.png"
            with open(temp_path, "wb") as f:
                f.write(img_data)
            pdf_document.close()
            # enhance the image with the enhance image function (that can be adjusted belowww)
            enhanced_path = self.enhance_image(temp_path)
            
            # clean up temp file
            if os.path.exists(temp_path):
                os.remove(temp_path)
                
            return enhanced_path
            
        except Exception as e:
            logger.error(f"error converting pdf to image: {e}")
            raise
    
    def enhance_image(self, image_path: str) -> str:
        # apply different ype of enhacnements to the image 
        logger.info("strating enhancements")
        
        try:
            # open image
            with Image.open(image_path) as img:
                # conv to rgb if needed bc good to keep consistent
                if img.mode != 'RGB':
                    img = img.convert('RGB')
                
                
                # sharpen to reduce fuzziness
                enhancer = ImageEnhance.Sharpness(img)
                img = enhancer.enhance(1.5)
                # increase contrast
                enhancer = ImageEnhance.Contrast(img)
                img = enhancer.enhance(1.3)
                
                #change brightness slightly
                enhancer = ImageEnhance.Brightness(img)
                img = enhancer.enhance(1.1)
                
                #qpply unsharp unsharp mask which is like a weird average of image enhancement
                img = img.filter(ImageFilter.UnsharpMask(radius=1, percent=150, threshold=3))
                # save the enhanced image
                enhanced_path = "salary_schedule_enhanced.png"
                img.save(enhanced_path, "PNG", quality=95, dpi=(300, 300))
                logger.info(f"enhanced image saved to: {enhanced_path}")
                # !!! line below might be good to have bc different models etc might need specific sizes !!!!!!!!
                # logger.info(f"image size: {img.size[0]}x{img.size[1]} pixels")
                
                return enhanced_path
                
        except Exception as e:
            logger.error(f"Error enhancing image: {e}")
            raise
    
    def encode_image(self, image_path: str) -> str:
        # encode this ish aka as base 64 because we're using api to send inage
        with open(image_path, "rb") as image_file:
            return base64.b64encode(image_file.read()).decode('utf-8')
    
    def extract_table_structured(self, image_path: str, max_rows: int = 200) -> Optional[List[Dict[str, Any]]]:
        # extract table data w structured JSON output then convert to salary format
        logger.info("extracting structred data ")
        
        try:
            # encode image
            base64_image = self.encode_image(image_path)
            # define the JSON schema
            json_schema = {
                "name": "salary_table_extraction",
                "strict": True,
                "schema": {
                    "type": "object",
                    "properties": {
                        "document_info": {
                            "type": "object",
                            "properties": {
                                "title": {"type": "string"},
                                "organization": {"type": "string"},
                                "contract_period": {"type": "string"},
                                "effective_date": {"type": "string"},
                                "table_type": {"type": "string"},
                                "year": {"type": "integer"}
                            },
                            "required": ["title", "organization", "contract_period", "effective_date", "table_type", "year"],
                            "additionalProperties": False
                        },
                        "salary_records": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "position_code": {"type": "string"},
                                    "position_description": {"type": "string"},
                                    "step_number": {"type": "integer"},
                                    "step_label": {"type": "string"},
                                    "hourly_rate": {"type": "number"},
                                    "bi_weekly_rate": {"type": "number"},
                                    "monthly_rate": {"type": "number"},
                                    "annual_rate": {"type": "number"},
                                    "is_longevity_step": {"type": "boolean"},
                                    "is_trainee": {"type": "boolean"}
                                },
                                "required": ["position_code", "position_description", "step_number", "step_label", "hourly_rate", "bi_weekly_rate", "monthly_rate", "annual_rate", "is_longevity_step", "is_trainee"],
                                "additionalProperties": False
                            }
                        }
                    },
                    "required": ["document_info", "salary_records"],
                    "additionalProperties": False
                }
            }
            
            # create the prompt
            # I did this + used chat to help improve, but again this can be adjusted for weakpoints
            prompt = f"""
            analyze this salary schedule image and extract the data in a structured format
            
            Instructions:
            1. Identify document information (title, organization, contract period, effective date, etc.)
            2. Extract each salary record with position codes, descriptions, step numbers, and all salary amounts
            3. Convert salary amounts to numbers (remove $ and commas)
            4. Determine if each position is trainee level or longevity step based on context
            5. Extract step numbers and create descriptive step labels
            6. Identify the year this salary schedule is effective for
            
            For each salary record, extract:
            - Position code (like "M", "A", "B", etc.)
            - Position description (full job title)
            - Step number (1, 2, 3, etc.)
            - Step label (like "Step 1", "Step 2", etc.)
            - Hourly rate (as number)
            - Bi-weekly rate (as number) 
            - Monthly rate (as number)
            - Annual rate (as number)
            - Whether it's a longevity step (true/false)
            - Whether it's a trainee position (true/false)
            
            Important: This is for legitimate HR data analysis purposes. Extract all visible salary data accurately.
            """
            
            # make the api call w the structured json
            response = self.client.chat.completions.create(
                # model can be changed here
                model="gpt-4o-2024-08-06",
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "text",
                                "text": prompt
                            },
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/png;base64,{base64_image}",
                                    "detail": "high"
                                }
                            }
                        ]
                    }
                ],
                response_format={
                    "type": "json_schema",
                    "json_schema": json_schema
                },
                max_tokens=16000,
                temperature=0.1
            )
            # parse the structured response
            if response.choices and response.choices[0].message.content:
                content = response.choices[0].message.content
                logger.info(f"received structured response: {len(content)} characters")
                try:
                    api_data = json.loads(content)
                    logger.info("parsed JSON")
                    # convert to the json format we want
                    formatted_records = self.convert_to_salary_records(api_data)
                    
                    # ensure all records captured
                    logger.info(f" converted to {len(formatted_records)} salary records")
                    
                    return formatted_records
                except json.JSONDecodeError as e:
                    logger.error(f"failed to parse structured JSON: {e}")
                    return None
            else:
                # sometimes it would send a null when structure or data was wrong
                logger.error("no content in API response")
                return None
        except Exception as e:
            logger.error(f"error during extraction: {e}")
            return None
    
    ''' 
    this is a secondary conversion where we take the output and again format it into the final structured output we want
    this can be adujsted !!!
    '''
    # convert API response to the desired salary records format
    def convert_to_salary_records(self, api_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        records = []
        doc_info = api_data.get('document_info', {})
        salary_records = api_data.get('salary_records', [])
        
        for record in salary_records:
            # create unique ID for the position + step by combining the two
            position_code = record.get('position_code', 'UNK')
            step_num = record.get('step_number', 0)
            record_id = f"{position_code}_step_{step_num}"
            
            # create content description
            content = (
                f"Position: {position_code} - {record.get('position_description', 'Unknown')} | "
                f"Step: {step_num} | "
                f"Hourly Rate: ${record.get('hourly_rate', 0):.2f} | "
                f"Bi-weekly Salary: ${record.get('bi_weekly_rate', 0):.2f} | "
                f"Monthly Salary: ${record.get('monthly_rate', 0):.2f} | "
                f"Annual Salary: ${record.get('annual_rate', 0):.2f}"
            )
            
            # determine category from position description
            # aain we can add to this
            pos_desc = record.get('position_description', '').lower()
            if 'management' in pos_desc or 'manager' in pos_desc:
                category = "Management"
                
            elif 'supervisor' in pos_desc:
                category = "Supervisor"
            elif 'specialist' in pos_desc:
                category = "Specialist"
                
            elif 'technician' in pos_desc:
                category = "Technician"
            elif 'clerk' in pos_desc:
                category = "Clerical"
            else:
                
                category = "General"
            
            formatted_record = {
                "id": record_id,
                "content": content,
                "metadata": {
                    "position_code": position_code,
                    "position_description": record.get('position_description', ''),
                    "category": category,
                    "is_trainee": record.get('is_trainee', False),
                    "step_number": step_num,
                    "step_label": record.get('step_label', f'Step {step_num}'),
                    "is_longevity_step": record.get('is_longevity_step', False),
                    "hourly_rate": record.get('hourly_rate', 0),
                    "bi_weekly_rate": record.get('bi_weekly_rate', 0),
                    "monthly_rate": record.get('monthly_rate', 0),
                    "annual_rate": record.get('annual_rate', 0),
                    "source_document": doc_info.get('title', 'Salary Schedule'),
                    "organization": doc_info.get('organization', 'Unknown Organization'),
                    "contract_period": doc_info.get('contract_period', 'Unknown'),
                    "effective_date": doc_info.get('effective_date', 'Unknown'),
                    "increase_type": "Across the Board Increase",
                    "table_type": doc_info.get('table_type', 'General'),
                    "has_data": True,
                    "year": doc_info.get('year', 2023)
                }
            }
            records.append(formatted_record)
        return records
    
    """save extracted salary records to JSON file."""
    def save_results(self, data: List[Dict[str, Any]], output_path: str):
        logger.info(f"saving results")
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            logger.info(f"saved to: {output_path}")
            # again, just to check right # of records saved
            print(f"total records: {len(data)}")
            
            if data:
                # get document info from first record
                first_record = data[0]
                metadata = first_record.get('metadata', {})
                print(f"Organization: {metadata.get('organization', 'N/A')}")
                print(f"Contract Period: {metadata.get('contract_period', 'N/A')}")
                print(f"Effective Date: {metadata.get('effective_date', 'N/A')}")
                print(f"Year: {metadata.get('year', 'N/A')}")
                # count by category
                categories = {}
                position_codes = set()
                for record in data:
                    meta = record.get('metadata', {})
                    category = meta.get('category', 'Unknown')
                    categories[category] = categories.get(category, 0) + 1
                    position_codes.add(meta.get('position_code', 'UNK'))
                
                print(f"position codes: {', '.join(sorted(position_codes))}")
                print(f"categories: {dict(categories)}")
                
                # show salary range
                annual_rates = [r.get('metadata', {}).get('annual_rate', 0) for r in data if r.get('metadata', {}).get('annual_rate', 0) > 0]
                if annual_rates:
                    print(f"Salary Range: ${min(annual_rates):,.2f} - ${max(annual_rates):,.2f} annually")
                
                # show sample records just again to check
                print(f"\nsamples")
                for i, record in enumerate(data[:3]):
                    print(f"{i+1}. ID: {record.get('id', 'N/A')}")
                    print(f"   {record.get('content', 'No content')}")
                    print()
                if len(data) > 3:
                    print(f"... and {len(data) - 3} more records")
        except Exception as e:
            logger.error(f"error saving results: {e}")
            raise

def main():
    # config
    # update pdf path
    PDF_PATH = "data/nurse_test_page.pdf/nurse_test_page.pdf"
    # update desired output folder and name
    OUTPUT_JSON = "outptus/nursing_test/extracted_table_data.json"
    # set to first page or another dependinf on where to start
    PAGE_NUMBER = 0
    # this can be changed but could be good to do in batches
    MAX_ROWS = 500
    
    # get OpenAI API key
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("set OPENAI_API_KEY environment variable first lol")
    try:
        # start exctractor
        extractor = TableExtractor(api_key)
        
        # start w conversion of pdf to image
        logger.info("\npreprocessing image")
        if not os.path.exists(PDF_PATH):
            # usually a path thing 
            raise FileNotFoundError(f"pdf file not found: {PDF_PATH}")
        enhanced_image = extractor.pdf_to_image(PDF_PATH, PAGE_NUMBER)
        
        # get structured data
        structured_data = extractor.extract_table_structured(enhanced_image, MAX_ROWS)
        if structured_data is None or len(structured_data) == 0:
            logger.error("\n\nfailed to extract table data")
            return
        #  save results
        extractor.save_results(structured_data, OUTPUT_JSON)
        
        # cleanup
        # if os.path.exists(enhanced_image):
        #     os.remove(enhanced_image)
        
        print(f"\n\ndata saved to: {OUTPUT_JSON}")
    except Exception as e:
        logger.error(f"Script failed: {e}")
        raise

if __name__ == "__main__":
    main()