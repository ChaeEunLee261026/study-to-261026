# 특정 폴더안에 __init__.py 파일이 존재하면, 그 폴더를 패키지로 인식
# 이 패키지를 import하면 __init__.py 파일이 실행

from . import operation
from . import geometry

print("calcpkg __init__.py")