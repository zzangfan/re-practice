import torch

# GPU(CUDA)가 도커 안에서 잘 잡히는지 확인하는 코드
device = "cuda" if torch.cuda.is_available() else "cpu"
print(f"현재 사용 중인 디바이스: {device}")

# 가상의 텐서(데이터) 생성 테스트
dummy_data = torch.randn(1, 3, 224, 224).to(device)
print(f"생성된 데이터 형태: {dummy_data.shape}")