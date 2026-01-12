开始时间：2026年1月6日
📍 阶段一：语言与数学基础（第1-6周）
第1周：Python基础
Day 1-2: 安装Python环境（Anaconda/Miniconda）+ VSCode/PyCharm配置
Day 3-4: 学习Python基础语法（变量、数据类型、条件语句、循环）
Day 5-6: 掌握列表、元组、字典、集合的操作
Day 7: 完成练习：实现一个学生成绩管理系统（增删改查）

第2周：Python进阶与科学计算
Day 1-2: 函数、类与面向对象编程
Day 3: 装饰器、迭代器、生成器
Day 4-5: NumPy基础（数组操作、广播、矩阵运算）
Day 6: Pandas数据处理（DataFrame、数据清洗、聚合）
Day 7: Matplotlib数据可视化 + 项目：用pandas分析一个真实数据集
作业: 用numpy实现矩阵乘法；用pandas清洗Kaggle上的Titanic数据集

第3周：线性代数基础
Day 1-2: 向量与矩阵基础（加减乘、转置、逆矩阵）
Day 3-4: 特征值与特征向量
Day 5-6: 奇异值分解（SVD）与主成分分析（PCA）
Day 7: 用NumPy实现PCA降维
资源: MIT 18.06 线性代数（Gilbert Strang）- 看前10讲

第4周：概率统计与微积分
Day 1-2: 概率基础（条件概率、贝叶斯定理、期望方差）
Day 3-4: 常见分布（正态、二项、泊松）+ 最大似然估计
Day 5-6: 偏导数、梯度、链式法则
Day 7: 手动实现梯度下降算法，拟合y=ax²+bx+c
作业: 从零实现线性回归（包括梯度计算）

第5周：Python高级特性
Day 1-2: 多线程与多进程（threading、multiprocessing）
Day 3-4: 异步编程（asyncio、async/await）
Day 5: 网络编程基础（requests、httpx）
Day 6-7: FastAPI框架入门，构建REST API
 项目: 用FastAPI搭建一个图片上传与处理服务

第6周：Go语言快速入门
Day 1-2: Go基础语法（变量、函数、结构体、接口）
Day 3-4: Go并发编程（goroutine、channel）
Day 5-6: Go网络编程（net/http、gin框架）
Day 7: 项目：用Go实现一个并发爬虫
作业: 用Go写一个高并发的HTTP代理服务器

📍 阶段二：深度学习基础（第7-12周）

第7周：神经网络入门
Day 1-2: 感知机与逻辑回归原理
Day 3-4: 前向传播与反向传播算法推导
Day 5-6: 手动实现一个2层神经网络（纯NumPy）
Day 7: Softmax分类器与交叉熵损失
作业: 不用框架，纯NumPy实现MNIST手写数字识别

第8周：PyTorch基础
Day 1-2: PyTorch张量操作与自动微分
Day 3-4: nn.Module与常用层（Linear、Conv2d、RNN）
Day 5-6: 数据加载（Dataset、DataLoader）与数据增强
Day 7: 用PyTorch重写MNIST分类器
 项目: 达到MNIST测试集98%+准确率

第9周：CNN与计算机视觉
Day 1-2: 卷积层、池化层、全连接层原理
Day 3-4: 经典CNN架构（LeNet、AlexNet、VGG、ResNet）
Day 5-6: 迁移学习与预训练模型使用
Day 7: CIFAR-10图像分类实战
作业: 用ResNet18在CIFAR-10上达到90%+准确率

第10周：RNN与序列建模
Day 1-2: RNN原理与梯度消失/爆炸问题
Day 3-4: LSTM与GRU详解
Day 5-6: 双向RNN与序列标注任务
Day 7: 实现一个简单的文本情感分类器
 项目: 用LSTM做股票价格预测

第11周：NLP基础与词向量
Day 1-2: 文本预处理（分词、去停用词、词干化）
Day 3-4: Word2Vec（CBOW与Skip-gram）
Day 5: GloVe与FastText
Day 6-7: 用gensim训练中文词向量
作业: 实现词向量的可视化（t-SNE）

第12周：Seq2Seq与Attention
Day 1-2: Encoder-Decoder架构
Day 3-4: Attention机制详解（Bahdanau与Luong）
Day 5-6: Beam Search解码策略
Day 7: 实现英中翻译模型
 项目: 构建一个简单的聊天机器人

📍 阶段三：大模型与行业技术栈（第13-24周）

第13周：Transformer架构精讲
Day 1-2: Self-Attention机制数学推导
Day 3-4: Multi-Head Attention与位置编码
Day 5-6: Transformer块的完整实现（从零开始）
Day 7: 训练一个小型Transformer做文本分类
作业: 手写完整的Transformer forward pass

第14周：BERT原理与应用
Day 1-2: BERT预训练任务（MLM、NSP）
Day 3-4: BERT架构与训练技巧
Day 5-6: HuggingFace transformers库使用
Day 7: 用bert-base-chinese做命名实体识别
 项目: 微调BERT做文本相似度计算

第15周：GPT系列与生成模型
Day 1-2: GPT、GPT-2、GPT-3架构演进
Day 3-4: 自回归生成与Temperature采样
Day 5-6: Prompt Engineering技巧
Day 7: 调用GPT-2生成中文文本
作业: 实现多样性采样策略（Top-k、Top-p）

第16周：大模型训练技巧
Day 1-2: 混合精度训练（FP16/BF16）
Day 3-4: 梯度累积与梯度检查点
Day 5-6: 学习率调度与warmup策略
Day 7: 分布式训练基础（DDP）
 项目: 训练一个小型GPT模型（125M参数）

第17周：参数高效微调（PEFT）
Day 1-2: LoRA原理与实现
Day 3-4: QLoRA与4-bit量化
Day 5: Prefix Tuning与P-Tuning
Day 6-7: Adapter与其他PEFT方法
 项目: 用LoRA微调LLaMA-2-7B做领域问答

第18周：模型量化与压缩
Day 1-2: INT8量化原理（对称vs非对称）
Day 3-4: GPTQ与AWQ量化方法
Day 5-6: 知识蒸馏原理与实践
Day 7: 模型剪枝技术
作业: 将7B模型量化到4-bit并测试性能

第19周：分布式训练深入
Day 1-2: DeepSpeed框架（ZeRO优化）
Day 3-4: FSDP（Fully Sharded Data Parallel）
Day 5-6: Megatron-LM与模型并行
Day 7: Pipeline并行与3D并行
 项目: 用DeepSpeed训练一个1B参数模型

第20周：模型推理优化
Day 1-2: vLLM高性能推理框架
Day 3-4: PagedAttention与KV Cache优化
Day 5-6: TensorRT与ONNX部署
Day 7: Triton Inference Server使用
作业: 搭建一个高吞吐的推理服务

第21周：RAG基础
Day 1-2: RAG架构与原理
Day 3-4: 向量数据库基础（相似度计算）
Day 5-6: LangChain框架入门
Day 7: 构建简单的文档问答系统
 项目: 基于PDF的知识问答助手

第22周：向量数据库与检索
Day 1-2: FAISS使用与索引类型
Day 3-4: Milvus部署与使用
Day 5-6: Weaviate与Qdrant对比
Day 7: 向量检索优化技巧
作业: 构建百万级向量检索系统

第23周：LangChain高级应用
Day 1-2: Chain、Agent与Tool概念
Day 3-4: Memory管理与对话历史
Day 5-6: 自定义Agent与ReAct模式
Day 7: LlamaIndex集成使用
项目: 多轮对话的智能客服系统

第24周：生产级部署
Day 1-2: FastAPI + 异步推理服务
Day 3-4: Docker容器化与镜像优化
Day 5-6: Kubernetes部署与扩缩容
Day 7: 监控与日志（Prometheus、Grafana）
项目: 部署一个生产级RAG系统

📍 阶段四：行业落地 & 高级技术（第25-36周）

第25周：多模态基础
Day 1-2: CLIP模型原理与对比学习
Day 3-4: BLIP与BLIP-2架构
Day 5-6: 图文检索实现
Day 7: 图像描述生成
 项目: 构建图文搜索引擎

第26周：视觉语言模型
Day 1-2: LLaVA与MiniGPT-4
Day 3-4: Flamingo与KOSMOS
Day 5-6: 视觉指令微调
Day 7: OCR + LLM应用
作业: 实现文档理解助手

第27周：RLHF与对齐技术
Day 1-2: RLHF原理（Reward Model + PPO）
Day 3-4: DPO（Direct Preference Optimization）
Day 5-6: Constitutional AI与安全对齐
Day 7: 红队测试与安全评估
 项目: 训练一个小型RLHF模型

第28周：开源大模型实践
Day 1-2: LLaMA系列模型使用
Day 3-4: Mistral与Mixtral（MoE）
Day 5: 千问（Qwen）系列
Day 6: Yi与DeepSeek模型
Day 7: 模型选型与benchmark对比
作业: 对比测试不同模型在特定任务上的表现

第29周：CUDA编程基础
Day 1-2: CUDA核函数与线程模型
Day 3-4: 共享内存与优化技巧
Day 5-6: cuBLAS与cuDNN使用
Day 7: Triton语言入门
 项目: 用CUDA实现矩阵乘法kernel

第30周：推理加速技术
Day 1-2: FlashAttention原理与使用
Day 3-4: Continuous Batching
Day 5-6: Speculative Decoding
Day 7: 编译优化（torch.compile）
作业: 实现2倍推理加速

第31周：分布式系统设计
Day 1-2: NCCL通信原理
Day 3-4: Ray与分布式训练
Day 5-6: Horovod框架使用
Day 7: 容错与checkpoint设计
项目: 搭建多机多卡训练集群

第32周：MLOps实践
Day 1-2: MLflow实验追踪
Day 3-4: Weights & Biases使用
Day 5-6: 模型版本管理（DVC、ModelHub）
Day 7: A/B测试与灰度发布
作业: 搭建完整的MLOps pipeline

第33周：高并发推理服务（Go）
Day 1-2: Go + gRPC服务框架
Day 3-4: Redis缓存策略
Day 5-6: Kafka消息队列集成
Day 7: 负载均衡与限流
项目: 用Go实现10000 QPS推理网关

第34周：推荐系统实战
Day 1-2: 召回策略（协同过滤、向量召回）
Day 3-4: 排序模型（Wide&Deep、DeepFM）
Day 5-6: 特征工程与在线serving
Day 7: 实时特征与Feature Store
项目: 电商推荐系统POC

第35周：搜索系统实战
Day 1-2: 倒排索引与BM25
Day 3-4: 语义搜索与混合检索
Day 5-6: Query理解与改写
Day 7: Learning to Rank
项目: 企业级搜索引擎

第36周：智能客服系统
Day 1-2: 意图识别与槽位填充
Day 3-4: 多轮对话管理
Day 5-6: 知识库构建与更新
Day 7: 人机协同与转人工策略
 项目: 完整的智能客服解决方案
📍 阶段五：实战项目 （第37-40周）

第37周：综合项目选型与设计
Day 1: 确定项目方向（从以下选一个）：
    ○ 企业知识库RAG系统
    ○ 多模态商品搜索引擎
    ○ 个性化内容推荐系统
    ○ 行业垂直大模型
Day 2-3: 技术架构设计与选型
Day 4-5: 数据准备与预处理
Day 6-7: 核心功能开发
输出: 项目计划书与技术架构图

第38周：项目开发与优化
Day 1-2: 模型训练/微调
Day 3-4: 推理服务开发
Day 5-6: 性能优化与测试
Day 7: 文档编写与代码整理
输出: GitHub开源项目（含README、Docker、测试用例）