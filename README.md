<!--
**TODO: edit this later

[![Contributors][contributors-shield]][contributors-url]
[![Forks][forks-shield]][forks-url]
[![Stargazers][stars-shield]][stars-url]
[![Issues][issues-shield]][issues-url]
[![project_license][license-shield]][license-url]
[![LinkedIn][linkedin-shield]][linkedin-url]
source .venv/bin/activate

-->

<!-- PROJECT LOGO -->
<h3 align="center" id = readme-top >Vision Model Based Table Extraction</h3>

<p align="center">
  <em>Extract structured JSON from complex PDF tables;
  Also, copare that approach with skipping JSON and doing direct Q&A—using a vision-capable LLM(in progress).</em>
  <br />
  <a href="#"><strong>Explore the docs »</strong></a>
  <br /><br />
</p>


<!-- table of contents -->
<details>
  <summary>Table of Contents</summary>
  <ol>
    <li><a href="#about-the-project">About The Project</a></li>
    <li><a href="#built-with">Built With</a></li>
    <li><a href="#getting-started">Getting Started</a></li>
    <li><a href="#usage">Usage</a></li>
    <li><a href="#cost--testing">Cost & Testing</a></li>
    <li><a href="#roadmap">Roadmap</a></li>
    <li><a href="#contributing">Contributing</a></li>
    <li><a href="#license">License</a></li>
    <li><a href="#contact">Contact</a></li>
    <li><a href="#acknowledgments">Acknowledgments</a></li>
  </ol>
</details>

## About The Project


This repo will work on two workflows with a vision-capable LLM (gpt-4o):

1. **Table --> JSON**: convert pages from a PDF (tables with merged headers / multi-row headers / irregular layouts) into structured JSON
2. **Direct Q&A**: skip extraction and test querying the vision model for answers directly from the table
2. **Testing and Analysis**: test and graph the accuracy of method 1, method 2, against ground truth answers
- determine the weak points and strengths of each method aka if there is a systematic weakpoint like page background color or specific numbers to alter either one of the scripts or finetine(?)

4. **OPTIONAL fun test if even needed??**: use tesseract + other libraries for non vision model extraction for a better priced alternative

<p align="right">(<a href="#top">back to top</a>)</p>

## Built With

* [![Python][Python.js]][Python-url]
* [![Jupyter][Jupyter.js]][Jupyter-url]
* add pillow + pymupdf/fitz + openai

<p align="right">(<a href="#top">back to top</a>)</p>

## Getting Started

### Prerequisites
- Python 3.10+
- (Optional) JupyterLab or VS Code
- OpenAI API key stored in `.env` 
- requirements from the .txt

```bash
pip install -r requirements.txt
```
# Under construction lol
### How to Use

1. Get an open AI Key at [fill this in later]()
- alternativeyl use another vision model of your choice but you'll have ot change the .env name and the model type in the script
2. Clone the repo
    ```sh
    git clone ....
    ```
4. Enter your API in `.env` **make sure it's ignored**
    ```js
    const OPEN_AI_KEY = "your key";
    ```

5. in the script, control f + erplace to find "enhanced_path" to change this value to calue of where you want the enhanced picture to go to model where it curenyl says gpt-4o-[some date] to change model

 "output path" etc and insert your...

6. Put your pdfs in the data/pdf folder

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- USAGE EXAMPLES -->

## How to change structure!
the structure is very strictly deifnned and not a one step process, but not too hard eihter, just cover all your bases
to change the info you want to extract, you have to start with the prompt, then the function/emthod ...
## Usage


<p align="right">(<a href="#readme-top">back to top</a>)</p>



## Contact

Melissa Castro >:p - melissa_castro@alumni.csusb.edu

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- ACKNOWLEDGMENTS -->

## Acknowledgments

-   [my dog, Balto]()
-   []()
-   []()

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- MARKDOWN LINKS & IMAGES -->
<!-- https://www.markdownguide.org/basic-syntax/#reference-style-links -->

[contributors-shield]: https://img.shields.io/github/contributors/melissaaapril/Multimodal-Rag-Agent.svg?style=for-the-badge
[contributors-url]: https://github.com/melissaaapril/Multimodal-Rag-Agent/graphs/contributors
[forks-shield]: https://img.shields.io/github/forks/melissaaapril/Multimodal-Rag-Agent.svg?style=for-the-badge
[forks-url]: https://github.com/melissaaapril/Multimodal-Rag-Agent/network/members
[stars-shield]: https://img.shields.io/github/stars/melissaaapril/Multimodal-Rag-Agent.svg?style=for-the-badge
[stars-url]: https://github.com/melissaaapril/Multimodal-Rag-Agent/stargazers
[issues-shield]: https://img.shields.io/github/issues/melissaaapril/Multimodal-Rag-Agent.svg?style=for-the-badge
[issues-url]: https://github.com/melissaaapril/Multimodal-Rag-Agent/issues
[license-shield]: https://img.shields.io/github/license/melissaaapril/Multimodal-Rag-Agent.svg?style=for-the-badge
[license-url]: https://github.com/melissaaapril/Multimodal-Rag-Agent/blob/master/LICENSE.txt
[linkedin-shield]: https://img.shields.io/badge/-LinkedIn-black.svg?style=for-the-badge&logo=linkedin&colorB=555
[linkedin-url]: https://linkedin.com/in/melissa-april-castro
[product-screenshot]: images/screenshot.png
[Python.js]: https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white
[Python-url]: https://www.python.org/
[Jupyter.js]: https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white
[Jupyter-url]: https://jupyter.org/
[HuggingFace.js]: https://img.shields.io/badge/Hugging%20Face-FF6C37?style=for-the-badge&logo=huggingface&logoColor=white
[HuggingFace-url]: https://huggingface.co/
[LangChain.js]: https://img.shields.io/badge/LangChain-FF9900?style=for-the-badge&logo=langchain&logoColor=white
[LangChain-url]: https://python.langchain.com/en/latest/
[PyTorch.js]: https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white
[PyTorch-url]: https://pytorch.org/
[Transformers.js]: https://img.shields.io/badge/Transformers-00BFFF?style=for-the-badge&logo=transformers&logoColor=white
[Transformers-url]: https://huggingface.co/docs/transformers/index
[Apache.js]: https://img.shields.io/badge/License-Apache%202.0-blue.svg?style=for-the-badge
[Apache-url]: https://opensource.org/licenses/Apache-2.0

<!-- copy this to add more
[React.js]: https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB
[React-url]: https://reactjs.org/
--> -->
