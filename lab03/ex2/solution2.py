import numpy as np
from sklearn.covariance import MinCovDet


def detect(train_data: np.ndarray, test_data: np.ndarray) -> list:
    covariants = MinCovDet().fit(train_data)
    m = covariants.mahalanobis(train_data)
    maximum = np.max(m)

    result = []

    for test in covariants.mahalanobis(test_data):
        if test > maximum:
            result.append(1)
        else:
            result.append(0)
    return result

