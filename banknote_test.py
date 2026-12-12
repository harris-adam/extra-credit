
import csv
from typing import List
from util import normalize_by_feature_scaling
from network import Network
from random import shuffle

if __name__ == "__main__":
    parameters_list: List[List[float]] = []
    classifications: List[List[float]] = []
    classes: List[int] = []
    with open('banknote.csv', mode='r') as banknote_file:
        notes: List = list(csv.reader(banknote_file))
        shuffle(notes)  # get our lines of data in random order
        for note in notes:
            # the last column is the label, so it is NOT part of the parameters
            parameters_list.append([float(n) for n in note[0:4]])
            if int(note[4]) == 0:
                classifications.append([1.0, 0.0])
            else:
                classifications.append([0.0, 1.0])
            classes.append(int(note[4]))
    normalize_by_feature_scaling(parameters_list)

    banknote_network: Network = Network([4, 6, 2], 0.3)

    def banknote_interpret_output(output: List[float]) -> int:
        if output[0] > output[1]:
            return 0
        return 1

    # train over the first 1000 notes 10 times
    trainers: List[List[float]] = parameters_list[0:1000]
    trainers_corrects: List[List[float]] = classifications[0:1000]
    for _ in range(10):
        banknote_network.train(trainers, trainers_corrects)

    # test over the remaining 372 notes
    testers: List[List[float]] = parameters_list[1000:]
    testers_corrects: List[int] = classes[1000:]
    results = banknote_network.validate(testers, testers_corrects, banknote_interpret_output)
    print(f"{results[0]} correct of {results[1]} = {results[2] * 100}%")
