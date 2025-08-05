# sys 모듈 가져오기
import sys  

# value에 정수형 0 할당
value = 0
# 정수형(int) 데이터의 메모리 크기 출력
print('int형 기본 크기 -->', sys.getsizeof(value))  

# value에 실수형 0.0 할당
value = 0.0 
# 실수형(float) 데이터의 메모리 크기 출력
print('float형 기본 크기 -->', sys.getsizeof(value))

# value에 불린형 True 할당
value = True
# 불린형(bool) 데이터의 메모리 크기 출력
print('bool형 기본 크기 -->', sys.getsizeof(value))

# value에 빈 문자열('') 할당
value = ''
# 문자열(str) 데이터의 메모리 크기 출력
print('str형 기본 크기 -->', sys.getsizeof(value))

# value에 빈 리스트([]) 할당
value = []
# 리스트(list) 데이터의 메모리 크기 출력
print('list형 기본 크기 -->', sys.getsizeof(value))

# value에 빈 튜플(()) 할당
value = ()
# 튜플(tuple) 데이터의 메모리 크기 출력
print('tuple형 기본 크기 -->', sys.getsizeof(value))

# value에 빈 딕셔너리({}) 할당
value = {}
# 딕셔너리(dictionary) 데이터의 메모리 크기 출력
print('dictionary형 기본 크기 -->', sys.getsizeof(value))

# value에 빈 집합(set()) 할당
value = set()
# 집합(set) 데이터의 메모리 크기 출력
print('set형 기본 크기 -->', sys.getsizeof(value))
