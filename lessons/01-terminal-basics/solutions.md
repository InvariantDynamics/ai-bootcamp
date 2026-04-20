# Lesson 01 Solutions

Example command sequence:

```bash
pwd
ls
mkdir summer-ai-lab
cd summer-ai-lab
touch ideas.txt todo.txt wins.txt
mkdir notes
cd notes
cd ..
pwd
echo $HOME
```

Expected understanding: `pwd` prints the full path of the current working directory.

Instructor note:

- `Ctrl+C` stops a running foreground process.
- `echo $HOME` is a safe first environment-variable example because students can connect it to “where my user folder lives.”
- celebrate visible change, not speed
- if a student gets lost, do not rescue too early; ask them to use `pwd` and explain what they see

Common mistakes and calm recovery:

- if `cd notes` fails, run `ls` and check whether the folder was created
- if the student is unsure where they are, run `pwd`
- if the student overshoots a directory, use `cd ..`
