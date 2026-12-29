'''
pip install virtualenv --> this will down a virtual box where we can use any particular version of libraries for some code portion with out conflicting with the original version (latest)
after download ti will ask for yes/no -->click yes then a foldser will created in workshop where it have a seperate env for python 

** to activate the env we need to wrte this in terminal first: 
.\env\Scripts\activate.psl
it will show a (env) karke in path (in powershell biut not visible in vscode)
to deactivate just write : deactivate
to check andas version: 
import pandas
pandas.__version__


if not using virtual box then what happen is when we download a particular version for some particular project then that library will overwrite with the new download one and it may ause error for other project which are s=using latet library rather than old one



to check what all package are downloadeed in my python then write :
pip freeze

pip freeze > requirements.txt --> this will write all the package namr in requirement.txt file by creating it

pip install -r requirements.txt 
this command will install all the package together 
this genrally used when we want to share our project with other then that user can type it and install all the required package in there system 

'''