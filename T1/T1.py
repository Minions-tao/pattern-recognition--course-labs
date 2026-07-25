import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(0)

# 1.1 生成相关二维数据（2000 样本）
N = 2000
X = rng.standard_normal((N, 2)) @ np.array([[2.0, 1.0],
                                            [1.0, 2.0]]).T
# 去均值
mu = X.mean(axis=0)
Xc = X - mu

# 1.2 PCA：按流程求协方差 → 特征分解 → 按特征值降序排序 → 仅做旋转投影
Cov = (Xc.T @ Xc) / N
eigvals, eigvecs = np.linalg.eigh(Cov)           # 对称阵用 eigh
idx = np.argsort(eigvals)[::-1]
eigvals = eigvals[idx]
U = eigvecs[:, idx]                               # 主轴（特征向量）

Y = Xc @ U                                        # 仅旋转（保留2维）

# 1.3 白化（PCA-whitening）：在旋转后再除以 sqrt(特征值)
D_inv_sqrt = np.diag(1.0 / np.sqrt(eigvals + 1e-8))
Z = Xc @ U @ D_inv_sqrt

# 画图
plt.figure(figsize=(5,4), dpi=160)
plt.scatter(Xc[:,0], Xc[:,1], s=6, alpha=0.6)
plt.title("(a) 输入数据（去均值后）"); plt.xlabel("x1"); plt.ylabel("x2"); plt.tight_layout()
plt.savefig("figure_a_input.png"); plt.show()

plt.figure(figsize=(5,4), dpi=160)
plt.scatter(Y[:,0], Y[:,1], s=6, alpha=0.6)
plt.title("(b) PCA（仅旋转，保留2维）"); plt.xlabel("PC1"); plt.ylabel("PC2"); plt.tight_layout()
plt.savefig("figure_b_pca.png"); plt.show()

plt.figure(figsize=(5,5), dpi=160)
plt.scatter(Z[:,0], Z[:,1], s=6, alpha=0.6)
plt.title("(c) 白化（PCA-whitening）"); plt.xlabel("z1"); plt.ylabel("z2")
plt.axis('equal'); plt.tight_layout()
plt.savefig("figure_c_whiten.png"); plt.show()
