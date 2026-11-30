# pyright: reportMissingImports=false
# pylint: disable=import-error
import re
from browser import document

insta_link=("https://instagram.com/imsha_by_ahmad")
def insta(event):
    i=document["insta-icon"]
    return insta_link


document["insta-icon"].bind("click",insta)
