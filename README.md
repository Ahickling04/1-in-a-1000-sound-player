This is a python script that has a 1 in 1000 chance to play a sound file of your choosing.
it has two files. an initialiser, to locate the file and then store it in .json file. And a main script that holds the random logic and plays the sound.

To run this you need to have python-vcl installed, which you can install using 
``pip install python-vlc``

To run the initialiser, go into the working directory and run 
``py __init__.py``

to run the main script go in the working directory and run
``py __main__.py``

At the moment there is an issue where the is no volume slider so that needs to be added.