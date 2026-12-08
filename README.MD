This project is a python CLI tool to convert MD files into HTML files that can be opened in a browser. 

This will implement one-click deployment and testing in GitHub, create a Docker image, and be usable through Docker on any computer. 


Note to self: remember to activate the venv session every time:
.\MD2HTML\.venv\Scripts\Activate.ps1

Run through docker by running:
docker run -it --rm -v "${PWD}:/data" ghcr.io/metalbear4-2243/md2html:latest
