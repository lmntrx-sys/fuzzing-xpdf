##In this repo I noticed a wierd comment in the Parser of the application.

```
if (buf1.isCmd("endstream")) {
    shift();
  } else {
    error(getPos(), "Missing 'endstream'");
    // kludge for broken PDF files: just add 5k to the length, and
    // hope its enough
    length += 5000;
  }
```

I saw this comment, and all my security researcher senses went up.
This may just be a misfire but, it is a rabithole that am willing to go down to see where it leads.
This folder is not to be confused with the main repo folder.
The subrepo folder is just a test to see how my research skills go up against real targets, 
rather than ones you're already sure of leading to a weakness.

I will do my best to try to record my testing journey, here in this readme.

My first fuzz setup/trial is more of a basic and primitiv approach to problem.
```$ afl-fuzz -i input/ -o output/ -x hello.dict -- ./fuzzing-xpdf/install/bin/pdftotext @@ /dev/null```
