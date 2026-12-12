# Extra Credit Assignment

In this optional problem set, you will use the neural network framework we went over in class (and you read the details of in Chapter 7 of CCSPiP) to perform classification on a data set of your own choosing.

You are provided a working neural network classifier in files `neuron.py`, `layer.py`, `network.py`, and `util.py`. It includes examples of it working on two data sets:
- `iris_test.py` which works on the classic data set of iris samples (Source [here](https://archive.ics.uci.edu/dataset/53/iris)). The samples are classified by species.
- `wine_test.py` which classifies wines (Source [here](https://archive.ics.uci.edu/dataset/109/wine)).

Your task in this problem set is to use the provided code (and your tweaks) to classify another data set accurately. You will need to:
- Identify a data set of at least 100 data points that you want to classify that is not similar to either of the above data sets
- Preprocess the data set to make it suitable for classification
- Train a neural network on the data set using the provided framework
- Test the neural network classifier on a testing set of at least 20 data points
- Achieve an accuracy of classification of at least 70%

Please make sure to include your data set in your repository. You can use any data set you want, as long as it is not a flower data set or a wine data set and is reasonably split amongst a minimum of two classes (you don't want a a data set that is say 95% one class).

You must use the provided neural network framework for performing the classification.

In order to test the data set, of course it will need to be labeled. You will need to know which data point is in which class.

**The neural network framework provided is slow and CPU bound. You will likely not want to use a data set with more than 1,000 data points (depending on the number of parameters in each point). You can try one a little bigger though if you're willing to wait. You will need to figure out how to structure your network. For example, you will need to determine how many nodes should be in each layer. Please pay attention to the rules below.**

## Rules

1. You must complete this problem set individually. You can discuss it with a friend, but you should not be copying their code or looking at their code.
2. You may not use any external libraries, just the Python standard library.
3. You must use a data set that you have created or found that is not about flowers or wine.
4. Your data set must have at least 100 total data points and your testing set should have at least 20 data points.
5. Do not accidentally include the data labels (the class of each data point) in the data that is used for training. The labels are just used for splitting the data set and testing it.
6. You must use the provided neural network framework for performing the classification. You may modify it in any way you would like. For example you could add your own activation function or add bias nodes.
7. You must achieve a 70% accuracy for the classification.
8. Your accuracy should still be above 70% when you change the training/testing split of the data set by shuffling.
9. Please cite all sources including GitHub Copilot for non-trivial snippets.

## Setup

1. Create your own **private** repository from this repo by hitting the "Use this template" button at the top of the page
2. Add me (@davecom) as a collaborator on your **private** repository.
3. Make sure the assignment is trivial to run for me. I should be able to run `python your_obvious_filename_test.py` and it should run your code and show your accuracy output.
4. Submit the link to your private repository on Canvas.

## Grading

You will receive full credit on this problem set (3 points) if you have followed all of the rules above and achieved the 70% accuracy rate. If you do not achieve the accuracy or violated one of the rules, I will holistically provide partial credit based on examining your code. Plagiarism will result in a 0 for the problem set.

## Note on Repository Access

This repository should stay private. If you make it public, you are possibly providing your solution to other students taking the class. Generally the problem sets in this class are not great portfolio projects because they are too small, or contain a significant portion of code that is not your own and therefore do not demonstrate your skill. Please keep your repository private so other students can't use your solution.
