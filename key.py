# Source - https://stackoverflow.com/a/72385710
# Posted by Rithvik Kandula, modified by community. See post 'Timeline' for change history
# Retrieved 2026-06-15, License - CC BY-SA 4.0

from getkey import getkey, keys
print("press enter")
var = getkey()

if var == keys.ENTER:
  print("You pressed enter")
else:
  print("You didnt")
