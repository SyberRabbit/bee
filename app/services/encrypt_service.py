import ahocorasick

# 假设黑名单你在逻辑层初始化一次
blacklist_words = ["clash", "翻墙", "vpn", "代理", "机场", "科学上网"]

# 构建 Aho-Corasick 自动机
automaton = ahocorasick.Automaton()
for idx, word in enumerate(blacklist_words):
    automaton.add_word(word, (idx, word))
automaton.make_automaton()

def encrypt(source_data: str) -> str:
    # 检查命中的敏感词
    hit_words = set()
    for end_index, (idx, word) in automaton.iter(source_data):
        hit_words.add(word)

    if hit_words:
        # 示例：命中违禁词，返回带提示的加密文本
        return f"【敏感词警告】命中关键词：{', '.join(hit_words)}"
    else:
        # 示例：返回简单“加密”后的文本（你可以替换为真实算法）
        return f"ENCRYPTED({source_data})"
