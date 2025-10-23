import numpy as np
SIZE = 5 # 원본 크기

## 넘파이 2차원 배열 생성
imageAry = np.random.randint(0, 255, size=(SIZE, SIZE))
print('### 1. 원본 ###')
print(imageAry)
np.save('Source', imageAry)

## (1) 10 증가후 저장
imageAry += 10
print('### 2. 10 증가 ###')
print(imageAry)
np.save('result1', imageAry)

## (2) 흑백 처리후 저장
