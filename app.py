import cgi

print("Content-type:text/html\n")

form = cgi.FieldStorage()
ch = form.getvalue("char")

print("<html><body>")

if ch.isalpha():
    print("<h3>The entered character is an alphabet.</h3>")
else:
    print("<h3>The entered character is not an alphabet.</h3>")

print("</body></html>")