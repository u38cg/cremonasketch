# CremonaSketch

**CremonaSketch**: an impure straightedge and compass drawing tool.

CremonaSketch is a Python library that provides facilities to draw SVG images with a straightedge and compass approach. For
simplicity, it is also possible to place arbitrary points on the Cartesian plane - hence impure.

## Getting Started

If you're new to Python, you might like to read through a generic introductory tutorial first.  In particular, knowing how 
to run a script and the meaning of the terms class, function, parameter, object and method will be useful.  We don't do much 
actual coding with CremonaScript; we just describe points, lines, and circles, but some idea what the error messages mean
will speed you along.  ChatGPT isn't good for much, but it is pretty good at Python - at least compared to your average 
violinist.

The tutorial files take you through the basics of CremonaSketch.  Each one has a series of steps which you should complete 
in order.  You'll understand it if you only read it, but when you want to use it, you'll find it slow going if you have to
keep referring back.

The CremonaSketch library has documentation "built in" to its code: in order to use this, we recommend a development 
environment of some kind.  You can get started with Python using a text editor and a terminal but the advanced facilities 
offered by modern development tools are extremely helpful, such as code colouring, debugging, linting, and automatic code 
formatting.  VSCode is a popular tool and available on all platforms.

## Installing

Option 1: use the script without installing

You'll need to install the svg.py library:
`pip install svg.py`

When you create a new file using CremonaSketch, (a copy of) the cremonasketch.py library must be in the same directory 
as your file.  

Option 2: install the script locally. Useful if you use it in different places.

Open a terminal, and in the same directory as the cremonasketch.py and pyproject.toml files, enter the command (ignoring 
the backticks):

`pip install -e .`

You should now be able to import from anywhere in the same way as a regular Python package.

## Reloader

For convenience, a simple html page which automatically reloads the svg output is provided.  In a terminal, run `python -m http.server`

This will start a simple web server on your local machine. In your web browser, go to `http://localhost:8000/reloader.html`.  This will automatically refresh once per second with any changes you make to the image.  (Note that you cannot simply open the page as a file, as newer browsers block such pages from loading subsequent files.)

Note that the page expects your output file to be called out.svg.  