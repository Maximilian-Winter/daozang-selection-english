# Daozang Translations

English machine translations of classical Chinese Daoist scriptures from the *Zhengtong Daozang* (正统道藏, the Ming-dynasty Daoist Canon of 1445), with the Python pipeline that produced them.

The collection centres on thunder rites (雷法), talismans (符), exorcism, and the hierarchies of the Daoist heavens. It includes, among others:

- the *Daofa huiyuan* (道法会元), the great Song–Yuan compendium of thunder rites, in 268 scrolls;
- both versions of the *Shangqing lingbao dafa* (上清灵宝大法);
- the *Duren jing* (灵宝无量度人上品妙经), the opening scripture of the Canon, in 61 scrolls;
- the *Wushang biyao* (无上秘要), a sixth-century Daoist encyclopedia;
- Tao Hongjing's *Chart of the Ranks of the Perfected* (洞玄灵宝真灵位业图);
- the *Yunji qiqian* (云笈七签), the Northern Song encyclopedia of Daoism, in 122 scrolls;
- the *Taiping jing* (太平经), the Han-dynasty *Scripture of Great Peace*, in the 57 scrolls preserved in the Canon, with its Tang digest;
- the *Great Cavern Scripture* (上清大洞真经), the *Yellow Court* (黄庭内景玉经) and the *Cantong qi* (周易参同契).

It also includes Li Quan's *Hidden Classic of Taibai* (太白阴经, 759), a Tang war manual with chapters on the Dunjia board and on the Liuren board, which it says the Mysterious Woman made, and Xu Dong's *Tiger Seal Classic* (虎钤经), a Song war manual in 20 scrolls and 210 sections. Three books explain the Dunjia board: the Song *Dunjia Classic of Talismanic Response* (遁甲符应经), the Ming *Dunjia Explained* (遁甲演义) and the *Great Compendium of Qimen Dunjia* (奇门遁甲统宗).

It also includes eight Ming and Qing novels of gods, immortals and demons, among them *Investiture of the Gods* (封神演义) and the *Unofficial History of the Female Immortals* (女仙外史), in which the Mysterious Woman of the Nine Heavens teaches the Heavenly Book.

## Source

All source texts come from the **Daizhige 2.0 corpus (殆知阁 2.0)**, published by qinxiaozhi at **[github.com/qinxiaozhi/dzg2.0](https://github.com/qinxiaozhi/dzg2.0)** under the GNU GPL v3. The scriptures are in its `道藏` folder, the war manuals in its `子藏` folder, the Dunjia books in its `易藏` folder and the novels in its `集藏` folder, from commit [`42f8944`](https://github.com/qinxiaozhi/dzg2.0/tree/42f8944f29cdb954fd838f4e558441250f0fcc70). Each translation begins with the path of its source file, and the tables below link every translation to that file.

## Curated translations

The [`curated/`](curated/) folder holds individually made translations. The first four are the surviving scriptures of the Writ of the Three Sovereigns (三皇文) tradition of the Cavern of Spirit (洞神). This was the text Ge Hong called the weightiest of all Daoist books, and the Tang court banned it in the 640s. Each text was translated in full, one at a time, by Claude Opus 5.5, and each comes with an introduction, notes and cross-references to the other texts. The first file also gives the history of the Writ, from Ge Hong and Bao Jing to the Tang ban, with references to the *Baopuzi* and the *Yunji qiqian*.

| Translation | Chinese title | Source file in dzg2.0 |
|---|---|---|
| [The Writ of the Three Sovereigns and the Song-era *Inner Secret Writ*](curated/sanhuang_neimiwen_seal_chapters.md) | 太清金阙玉华仙书八极神章三皇内秘文 | [正统道藏洞神部/方法类/太清金阙玉华仙书八极神章三皇内秘文.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%A5%9E%E9%83%A8/%E6%96%B9%E6%B3%95%E7%B1%BB/%E5%A4%AA%E6%B8%85%E9%87%91%E9%98%99%E7%8E%89%E5%8D%8E%E4%BB%99%E4%B9%A6%E5%85%AB%E6%9E%81%E7%A5%9E%E7%AB%A0%E4%B8%89%E7%9A%87%E5%86%85%E7%A7%98%E6%96%87.txt) |
| [Scripture of the Primal Transformations of the Eight Emperors](curated/dongshen_badi_yuanbian_jing.md) | 洞神八帝元变经 | [正统道藏正一部/洞神八帝元变经.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%AD%A3%E4%B8%80%E9%83%A8/%E6%B4%9E%E7%A5%9E%E5%85%AB%E5%B8%9D%E5%85%83%E5%8F%98%E7%BB%8F.txt) |
| [Scripture of the Wondrous Essence of the Eight Emperors](curated/dongshen_badi_miaojing.md) | 洞神八帝妙精经 | [正统道藏洞神部/本文类/洞神八帝妙精经.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%A5%9E%E9%83%A8/%E6%9C%AC%E6%96%87%E7%B1%BB/%E6%B4%9E%E7%A5%9E%E5%85%AB%E5%B8%9D%E5%A6%99%E7%B2%BE%E7%BB%8F.txt) |
| [The Ordination Rites of the Three Sovereigns](curated/dongshen_sanhuang_ordination.md) | 太上洞神三皇仪, 太上洞神三皇传授仪 | [正统道藏洞神部/威仪类/太上洞神三皇仪.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%A5%9E%E9%83%A8/%E5%A8%81%E4%BB%AA%E7%B1%BB/%E5%A4%AA%E4%B8%8A%E6%B4%9E%E7%A5%9E%E4%B8%89%E7%9A%87%E4%BB%AA.txt), [正统道藏正一部/太上洞神三皇传授仪.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%AD%A3%E4%B8%80%E9%83%A8/%E5%A4%AA%E4%B8%8A%E6%B4%9E%E7%A5%9E%E4%B8%89%E7%9A%87%E4%BC%A0%E6%8E%88%E4%BB%AA.txt) |

[`curated/xuannu_dossier.md`](curated/xuannu_dossier.md) gathers the texts on the gifts the Mysterious Woman of the Nine Heavens (九天玄女) gave the Yellow Emperor, with new translations and charts reconstructed from the surviving manuals. It covers the biography in Du Guangting's *Yongcheng jixian lu*, the formation charts of the *Woqi jing*, the Taiyi board of the *Taiyi jinjing shijing* the Dunjia board of the *Taibai yinjing* and *Dunjia fuying jing*, the Liuren board, which the *Taibai yinjing* calls "the Mysterious Woman's board", the Charts of the True Forms of the Five Peaks, the Five Talismans of Numinous Treasure, and a search for the Seal of the Five Brilliances. Sources: [道藏/正统道藏洞神部/谱箓类/墉城集仙录.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%A5%9E%E9%83%A8/%E8%B0%B1%E7%AE%93%E7%B1%BB/%E5%A2%89%E5%9F%8E%E9%9B%86%E4%BB%99%E5%BD%95.txt), [子藏/兵家/握奇经.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E5%AD%90%E8%97%8F/%E5%85%B5%E5%AE%B6/%E6%8F%A1%E5%A5%87%E7%BB%8F.txt), [易藏/术数/太乙金镜式经.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E6%98%93%E8%97%8F/%E6%9C%AF%E6%95%B0/%E5%A4%AA%E4%B9%99%E9%87%91%E9%95%9C%E5%BC%8F%E7%BB%8F.txt).

[`curated/sayings.md`](curated/sayings.md) collects short passages from all the translations, each with its Chinese, source and a note.

## About the batch translations (`translations/main/`)

- They were made by Claude Sonnet 5.5 (Anthropic) through the Message Batches API. Each text was split into chunks of about 3,000–4,000 characters, which were translated in order.
- Every chunk is translated in full, including litanies, lists of names and incantations. Interlinear notes in the source appear as `[Note: …]`.
- A shared [glossary](glossary.md) fixes the English renderings of deities, offices and ritual terms. On first use in a chunk, each term is followed by its Chinese in parentheses.
- The source texts contain no talisman drawings, diagrams or seal images. Where the text refers to one, the translation reads `[talisman — image not in source]`.
- Recipes that call for toxic substances (cinnabar, mercury, realgar, arsenic, lead) are translated as written and marked `[Toxic: …]`. They are historical documents, not instructions to follow.
- These are reading translations made by a machine and not reviewed by a specialist. Rare technical terms may be rendered loosely. Check the source before quoting any passage as authoritative.

## About the novels (`translations/novels/`)

- They were made by Claude Opus 5.5 through the Message Batches API, in chunks of about 3,000–4,000 characters. Each book has its own list of fixed names in [`styles/names/`](styles/names/).
- The style prompt [`styles/voice.md`](styles/voice.md) takes James Legge's *Zhuangzi* (1891) as its model for vivid, concrete language. [`styles/tales.md`](styles/tales.md) adds the rules for storytelling, dialogue and chapter headings.
- Remarks by traditional commentators are translated under "Commentary" or as `[Comment: …]`. The prompt tells the model to leave out modern word notes that run into some source files. Other notes in square brackets are the translator's. Passages that could not be read are marked `[…]`.
- `女仙外史.txt` is damaged in lines 2163 and 3123. In each line one byte is missing between ！ and 《, which garbles the rest of the line. The translation follows the restored text. To restore a line, encode it in GB18030 from that ！ on, drop the first byte and decode the rest as GBK. The last punctuation mark of each line is also damaged and was chosen from the context.
- Like the translations in `translations/main/`, these are reading translations made by a machine and not reviewed by a specialist.

## About the handbooks (`translations/handbooks/`)

- They were made by Claude Opus 5.5 through the Message Batches API, in chunks of about 3,000–4,000 characters. The prompt is [`styles/voice.md`](styles/voice.md) and [`styles/manuals.md`](styles/manuals.md), which fixes the English names of the generals, stars, gates and methods of the boards.
- Notes in the source and the translator's own notes both appear as `[Note: …]`. Some of the translator's notes give the source's reading where the translation corrects it, or mark a place where an entry seems to be missing. Passages that could not be read are marked `[…]`.
- In *The Hidden Classic of Taibai*, the English title and the heading levels were made consistent after translation, and a note was added in scroll 10 where the Six Ding is missing from the camp layout.
- In *The Tiger Seal Classic*, each chunk was translated with the list of fixed names in [`styles/names/huqian.md`](styles/names/huqian.md). Two repeated headings were removed after translation. `虎钤经.txt` has 94 damaged characters, most of them rare characters replaced by a wrong symbol. Before translation, 63 of them were replaced or removed. [`repairs/huqian_jing.py`](repairs/huqian_jing.py) lists each repair with its evidence. The other 31 were left as they are in the source. Not all of them are marked `[…]` in the translation.
- `神机制敌太白阴经.txt` is used for the *Taibai yinjing*. The other copy in dzg2.0, `太白阴经.txt`, has scrambled text in line 987.
- The three Dunjia books were translated with the list of fixed titles and pattern names in [`styles/names/dunjia.md`](styles/names/dunjia.md). In *Dunjia Explained* and the *Great Compendium*, the numbers in the scroll headings were changed to digits after translation. The modern introductions in the files of the *Dunjia Classic of Talismanic Response* and *Dunjia Explained* are not translated (`start_line` in `texts.json`). References to figures that are not in the file of *Dunjia Explained* appear as `[diagram — image not in source]`.
- Scroll 3 of the *Dunjia Classic of Talismanic Response* is missing in the source (卷下（缺）). Scrolls 4 to 9 of the *Great Compendium* are omitted in the source (卷之四～九（略）). Its table of contents lists the 18 yang and yin configurations for these scrolls.
- Some recipes call for toxic substances. They are translated as written, and some are marked `[Toxic: …]`. A recipe without this mark may also be toxic. They are historical documents, not instructions to follow.
- Like the other batch translations, these are reading translations made by a machine and not reviewed by a specialist. Check the source before relying on a rule or a number.

## Contents of `translations/main/`

### Thunder rites, exorcism and spirit codes

| Translation | Chinese title | Characters | Source file in dzg2.0 |
|---|---|---:|---|
| [daofa_huiyuan](translations/main/daofa_huiyuan.md) | 道法会元 | 1,419,629 | [正统道藏正一部/道法会元.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%AD%A3%E4%B8%80%E9%83%A8/%E9%81%93%E6%B3%95%E4%BC%9A%E5%85%83.txt) |
| [fahai_yizhu](translations/main/fahai_yizhu.md) | 法海遗珠 | 223,126 | [正统道藏太平部/法海遗珠.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E5%A4%AA%E5%B9%B3%E9%83%A8/%E6%B3%95%E6%B5%B7%E9%81%97%E7%8F%A0.txt) |
| [shangqing_lingbao_dafa_song](translations/main/shangqing_lingbao_dafa_song.md) | 上清灵宝大法 | 471,449 | [正统道藏正一部/上清灵宝大法（宋）.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%AD%A3%E4%B8%80%E9%83%A8/%E4%B8%8A%E6%B8%85%E7%81%B5%E5%AE%9D%E5%A4%A7%E6%B3%95%EF%BC%88%E5%AE%8B%EF%BC%89.txt) |
| [shangqing_lingbao_dafa_jin_yunzhong](translations/main/shangqing_lingbao_dafa_jin_yunzhong.md) | 上清灵宝大法 | 298,325 | [正统道藏正一部/上清灵宝大法（宋金尤中）.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%AD%A3%E4%B8%80%E9%83%A8/%E4%B8%8A%E6%B8%85%E7%81%B5%E5%AE%9D%E5%A4%A7%E6%B3%95%EF%BC%88%E5%AE%8B%E9%87%91%E5%B0%A4%E4%B8%AD%EF%BC%89.txt) |
| [lingbao_duren_shangjing_dafa](translations/main/lingbao_duren_shangjing_dafa.md) | 灵宝无量度人上经大法 | 322,308 | [正统道藏洞真部/方法类/灵宝无量度人上经大法.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%9C%9F%E9%83%A8/%E6%96%B9%E6%B3%95%E7%B1%BB/%E7%81%B5%E5%AE%9D%E6%97%A0%E9%87%8F%E5%BA%A6%E4%BA%BA%E4%B8%8A%E7%BB%8F%E5%A4%A7%E6%B3%95.txt) |
| [shenxiao_zishu_dafa](translations/main/shenxiao_zishu_dafa.md) | 高上神霄玉清真王紫书大法 | 84,939 | [正统道藏正一部/高上神霄玉清真王紫书大法.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%AD%A3%E4%B8%80%E9%83%A8/%E9%AB%98%E4%B8%8A%E7%A5%9E%E9%9C%84%E7%8E%89%E6%B8%85%E7%9C%9F%E7%8E%8B%E7%B4%AB%E4%B9%A6%E5%A4%A7%E6%B3%95.txt) |
| [zhuguo_jiumin_zongzhen_miyao](translations/main/zhuguo_jiumin_zongzhen_miyao.md) | 太上助国救民总真秘要 | 69,083 | [正统道藏正一部/太上助国救民总真秘要.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%AD%A3%E4%B8%80%E9%83%A8/%E5%A4%AA%E4%B8%8A%E5%8A%A9%E5%9B%BD%E6%95%91%E6%B0%91%E6%80%BB%E7%9C%9F%E7%A7%98%E8%A6%81.txt) |
| [sandong_shenzhou](translations/main/sandong_shenzhou.md) | 太上三洞神咒 | 96,263 | [正统道藏洞真部/本文类/太上三洞神咒.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%9C%9F%E9%83%A8/%E6%9C%AC%E6%96%87%E7%B1%BB/%E5%A4%AA%E4%B8%8A%E4%B8%89%E6%B4%9E%E7%A5%9E%E5%92%92.txt) |
| [qingwei_yuanjiang_dafa](translations/main/qingwei_yuanjiang_dafa.md) | 清微元降大法 | 47,033 | [正统道藏洞真部/方法类/清微元降大法.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%9C%9F%E9%83%A8/%E6%96%B9%E6%B3%95%E7%B1%BB/%E6%B8%85%E5%BE%AE%E5%85%83%E9%99%8D%E5%A4%A7%E6%B3%95.txt) |
| [qingwei_zhaifa](translations/main/qingwei_zhaifa.md) | 清微斋法 | 22,189 | [正统道藏洞真部/方法类/清微斋法.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%9C%9F%E9%83%A8/%E6%96%B9%E6%B3%95%E7%B1%BB/%E6%B8%85%E5%BE%AE%E6%96%8B%E6%B3%95.txt) |
| [qingwei_shenlie_mifa](translations/main/qingwei_shenlie_mifa.md) | 清微神烈秘法 | 9,229 | [正统道藏洞真部/方法类/清微神烈秘法.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%9C%9F%E9%83%A8/%E6%96%B9%E6%B3%95%E7%B1%BB/%E6%B8%85%E5%BE%AE%E7%A5%9E%E7%83%88%E7%A7%98%E6%B3%95.txt) |
| [qingwei_danjue](translations/main/qingwei_danjue.md) | 清微丹诀 | 3,554 | [正统道藏洞真部/众术类/清微丹诀.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%9C%9F%E9%83%A8/%E4%BC%97%E6%9C%AF%E7%B1%BB/%E6%B8%85%E5%BE%AE%E4%B8%B9%E8%AF%80.txt) |
| [qingwei_xianpu](translations/main/qingwei_xianpu.md) | 清微仙谱 | 5,611 | [正统道藏洞真部/谱箓类/清微仙谱.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%9C%9F%E9%83%A8/%E8%B0%B1%E7%AE%93%E7%B1%BB/%E6%B8%85%E5%BE%AE%E4%BB%99%E8%B0%B1.txt) |
| [qingwei_xuanshu_zougao_yi](translations/main/qingwei_xuanshu_zougao_yi.md) | 清微玄枢奏告仪 | 4,480 | [正统道藏洞真部/威仪类/清微玄枢奏告仪.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%9C%9F%E9%83%A8/%E5%A8%81%E4%BB%AA%E7%B1%BB/%E6%B8%85%E5%BE%AE%E7%8E%84%E6%9E%A2%E5%A5%8F%E5%91%8A%E4%BB%AA.txt) |
| [shangqing_tianxin_zhengfa](translations/main/shangqing_tianxin_zhengfa.md) | 上清天心正法 | 27,920 | [正统道藏洞玄部/方法类/上清天心正法.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%8E%84%E9%83%A8/%E6%96%B9%E6%B3%95%E7%B1%BB/%E4%B8%8A%E6%B8%85%E5%A4%A9%E5%BF%83%E6%AD%A3%E6%B3%95.txt) |
| [shangqing_beiji_tianxin_zhengfa](translations/main/shangqing_beiji_tianxin_zhengfa.md) | 上清北极天心正法 | 11,398 | [正统道藏洞玄部/方法类/上清北极天心正法.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%8E%84%E9%83%A8/%E6%96%B9%E6%B3%95%E7%B1%BB/%E4%B8%8A%E6%B8%85%E5%8C%97%E6%9E%81%E5%A4%A9%E5%BF%83%E6%AD%A3%E6%B3%95.txt) |
| [beidi_fumo_shenzhou_miaojing](translations/main/beidi_fumo_shenzhou_miaojing.md) | 太上元始天尊说北帝伏魔神咒妙经 | 35,871 | [正统道藏正一部/太上元始天尊说北帝伏魔神咒妙经.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%AD%A3%E4%B8%80%E9%83%A8/%E5%A4%AA%E4%B8%8A%E5%85%83%E5%A7%8B%E5%A4%A9%E5%B0%8A%E8%AF%B4%E5%8C%97%E5%B8%9D%E4%BC%8F%E9%AD%94%E7%A5%9E%E5%92%92%E5%A6%99%E7%BB%8F.txt) |
| [beidi_fumo_jianfa_jiantan_yi](translations/main/beidi_fumo_jianfa_jiantan_yi.md) | 北帝伏魔经法建坛仪 | 6,826 | [正统道藏正一部/北帝伏魔经法建坛仪.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%AD%A3%E4%B8%80%E9%83%A8/%E5%8C%97%E5%B8%9D%E4%BC%8F%E9%AD%94%E7%BB%8F%E6%B3%95%E5%BB%BA%E5%9D%9B%E4%BB%AA.txt) |
| [leifa_yixuan_pian](translations/main/leifa_yixuan_pian.md) | 雷法议玄篇 | 4,878 | [正统道藏正一部/雷法议玄篇.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%AD%A3%E4%B8%80%E9%83%A8/%E9%9B%B7%E6%B3%95%E8%AE%AE%E7%8E%84%E7%AF%87.txt) |
| [yushu_baojing](translations/main/yushu_baojing.md) | 九天应元雷声普化天尊玉枢宝经 | 4,028 | [正统道藏洞真部/本文类/九天应元雷声普化天尊玉枢宝经.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%9C%9F%E9%83%A8/%E6%9C%AC%E6%96%87%E7%B1%BB/%E4%B9%9D%E5%A4%A9%E5%BA%94%E5%85%83%E9%9B%B7%E5%A3%B0%E6%99%AE%E5%8C%96%E5%A4%A9%E5%B0%8A%E7%8E%89%E6%9E%A2%E5%AE%9D%E7%BB%8F.txt) |
| [yushu_baojing_jizhu](translations/main/yushu_baojing_jizhu.md) | 九天应元雷声普化天尊玉枢宝经集注 | 18,863 | [正统道藏洞真部/玉诀类/九天应元雷声普化天尊玉枢宝经集注.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%9C%9F%E9%83%A8/%E7%8E%89%E8%AF%80%E7%B1%BB/%E4%B9%9D%E5%A4%A9%E5%BA%94%E5%85%83%E9%9B%B7%E5%A3%B0%E6%99%AE%E5%8C%96%E5%A4%A9%E5%B0%8A%E7%8E%89%E6%9E%A2%E5%AE%9D%E7%BB%8F%E9%9B%86%E6%B3%A8.txt) |
| [yushu_baochan](translations/main/yushu_baochan.md) | 九天应元雷声普化天尊玉枢宝忏 | 3,359 | [正统道藏洞真部/威仪类/九天应元雷声普化天尊玉枢宝忏.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%9C%9F%E9%83%A8/%E5%A8%81%E4%BB%AA%E7%B1%BB/%E4%B9%9D%E5%A4%A9%E5%BA%94%E5%85%83%E9%9B%B7%E5%A3%B0%E6%99%AE%E5%8C%96%E5%A4%A9%E5%B0%8A%E7%8E%89%E6%9E%A2%E5%AE%9D%E5%BF%8F.txt) |
| [leiting_yushu_youzui_fachan](translations/main/leiting_yushu_youzui_fachan.md) | 雷霆玉枢宥罪法忏 | 2,674 | [正统道藏洞真部/威仪类/雷霆玉枢宥罪法忏.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%9C%9F%E9%83%A8/%E5%A8%81%E4%BB%AA%E7%B1%BB/%E9%9B%B7%E9%9C%86%E7%8E%89%E6%9E%A2%E5%AE%A5%E7%BD%AA%E6%B3%95%E5%BF%8F.txt) |
| [leiting_yujing](translations/main/leiting_yujing.md) | 无上九霄玉清大梵紫微玄都雷霆玉经 | 9,992 | [正统道藏洞真部/本文类/无上九霄玉清大梵紫微玄都雷霆玉经.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%9C%9F%E9%83%A8/%E6%9C%AC%E6%96%87%E7%B1%BB/%E6%97%A0%E4%B8%8A%E4%B9%9D%E9%9C%84%E7%8E%89%E6%B8%85%E5%A4%A7%E6%A2%B5%E7%B4%AB%E5%BE%AE%E7%8E%84%E9%83%BD%E9%9B%B7%E9%9C%86%E7%8E%89%E7%BB%8F.txt) |
| [chaotian_xielei_zhenjing](translations/main/chaotian_xielei_zhenjing.md) | 太上说朝天谢雷真经 | 4,861 | [正统道藏洞真部/本文类/太上说朝天谢雷真经.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%9C%9F%E9%83%A8/%E6%9C%AC%E6%96%87%E7%B1%BB/%E5%A4%AA%E4%B8%8A%E8%AF%B4%E6%9C%9D%E5%A4%A9%E8%B0%A2%E9%9B%B7%E7%9C%9F%E7%BB%8F.txt) |
| [guandou_zhongxiao_wulei_mifa](translations/main/guandou_zhongxiao_wulei_mifa.md) | 贯斗忠孝五雷武侯秘法 | 4,646 | [正统道藏洞玄部/众术类/贯斗忠孝五雷武侯秘法.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%8E%84%E9%83%A8/%E4%BC%97%E6%9C%AF%E7%B1%BB/%E8%B4%AF%E6%96%97%E5%BF%A0%E5%AD%9D%E4%BA%94%E9%9B%B7%E6%AD%A6%E4%BE%AF%E7%A7%98%E6%B3%95.txt) |
| [qingxuan_leiling_jing](translations/main/qingxuan_leiling_jing.md) | 太上说青玄雷令法行因地妙经 | 1,600 | [正统道藏正一部/太上说青玄雷令法行因地妙经.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%AD%A3%E4%B8%80%E9%83%A8/%E5%A4%AA%E4%B8%8A%E8%AF%B4%E9%9D%92%E7%8E%84%E9%9B%B7%E4%BB%A4%E6%B3%95%E8%A1%8C%E5%9B%A0%E5%9C%B0%E5%A6%99%E7%BB%8F.txt) |
| [fenglei_yubu_zhimo_shenzhou_jing](translations/main/fenglei_yubu_zhimo_shenzhou_jing.md) | 太上洞玄三洞开天风雷禹步制魔神咒经 | 1,295 | [正统道藏洞玄部/本文类/太上洞玄三洞开天风雷禹步制魔神咒经.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%8E%84%E9%83%A8/%E6%9C%AC%E6%96%87%E7%B1%BB/%E5%A4%AA%E4%B8%8A%E6%B4%9E%E7%8E%84%E4%B8%89%E6%B4%9E%E5%BC%80%E5%A4%A9%E9%A3%8E%E9%9B%B7%E7%A6%B9%E6%AD%A5%E5%88%B6%E9%AD%94%E7%A5%9E%E5%92%92%E7%BB%8F.txt) |
| [yunlei_tiantong_yinfan_xianjing](translations/main/yunlei_tiantong_yinfan_xianjing.md) | 太上泰清皇老帝君运雷天童隐梵仙经 | 1,270 | [正统道藏洞神部/本文类/太上泰清皇老帝君运雷天童隐梵仙经.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%A5%9E%E9%83%A8/%E6%9C%AC%E6%96%87%E7%B1%BB/%E5%A4%AA%E4%B8%8A%E6%B3%B0%E6%B8%85%E7%9A%87%E8%80%81%E5%B8%9D%E5%90%9B%E8%BF%90%E9%9B%B7%E5%A4%A9%E7%AB%A5%E9%9A%90%E6%A2%B5%E4%BB%99%E7%BB%8F.txt) |
| [nvqing_guilv](translations/main/nvqing_guilv.md) | 女青鬼律 | 11,414 | [正统道藏洞神部/戒律类/女青鬼律.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%A5%9E%E9%83%A8/%E6%88%92%E5%BE%8B%E7%B1%BB/%E5%A5%B3%E9%9D%92%E9%AC%BC%E5%BE%8B.txt) |
| [shangqing_gusui_lingwen_guilv](translations/main/shangqing_gusui_lingwen_guilv.md) | 上清骨髓灵文鬼律 | 12,191 | [正统道藏洞玄部/戒律类/上清骨髓灵文鬼律.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%8E%84%E9%83%A8/%E6%88%92%E5%BE%8B%E7%B1%BB/%E4%B8%8A%E6%B8%85%E9%AA%A8%E9%AB%93%E7%81%B5%E6%96%87%E9%AC%BC%E5%BE%8B.txt) |

### Talisman texts (神符类 sections of the three Caverns)

| Translation | Chinese title | Characters | Source file in dzg2.0 |
|---|---|---:|---|
| [上清太一金阙玉玺金真纪](translations/main/%E4%B8%8A%E6%B8%85%E5%A4%AA%E4%B8%80%E9%87%91%E9%98%99%E7%8E%89%E7%8E%BA%E9%87%91%E7%9C%9F%E7%BA%AA.md) | 上清太一金阙玉玺金真纪 | 1,975 | [正统道藏洞玄部/神符类/上清太一金阙玉玺金真纪.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%8E%84%E9%83%A8/%E7%A5%9E%E7%AC%A6%E7%B1%BB/%E4%B8%8A%E6%B8%85%E5%A4%AA%E4%B8%80%E9%87%91%E9%98%99%E7%8E%89%E7%8E%BA%E9%87%91%E7%9C%9F%E7%BA%AA.txt) |
| [上清辖落七元符](translations/main/%E4%B8%8A%E6%B8%85%E8%BE%96%E8%90%BD%E4%B8%83%E5%85%83%E7%AC%A6.md) | 上清豁落七元符 | 307 | [正统道藏洞玄部/神符类/上清辖落七元符.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%8E%84%E9%83%A8/%E7%A5%9E%E7%AC%A6%E7%B1%BB/%E4%B8%8A%E6%B8%85%E8%BE%96%E8%90%BD%E4%B8%83%E5%85%83%E7%AC%A6.txt) |
| [上清金母求仙上法](translations/main/%E4%B8%8A%E6%B8%85%E9%87%91%E6%AF%8D%E6%B1%82%E4%BB%99%E4%B8%8A%E6%B3%95.md) | 上清金母求仙上法 | 2,509 | [正统道藏洞玄部/神符类/上清金母求仙上法.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%8E%84%E9%83%A8/%E7%A5%9E%E7%AC%A6%E7%B1%BB/%E4%B8%8A%E6%B8%85%E9%87%91%E6%AF%8D%E6%B1%82%E4%BB%99%E4%B8%8A%E6%B3%95.txt) |
| [太上洞玄灵宝五岳真符](translations/main/%E5%A4%AA%E4%B8%8A%E6%B4%9E%E7%8E%84%E7%81%B5%E5%AE%9D%E4%BA%94%E5%B2%B3%E7%9C%9F%E7%AC%A6.md) | 太上洞玄灵宝五岳神符 | 2,992 | [正统道藏洞玄部/神符类/太上洞玄灵宝五岳真符.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%8E%84%E9%83%A8/%E7%A5%9E%E7%AC%A6%E7%B1%BB/%E5%A4%AA%E4%B8%8A%E6%B4%9E%E7%8E%84%E7%81%B5%E5%AE%9D%E4%BA%94%E5%B2%B3%E7%9C%9F%E7%AC%A6.txt) |
| [太上洞玄灵宝大纲钞](translations/main/%E5%A4%AA%E4%B8%8A%E6%B4%9E%E7%8E%84%E7%81%B5%E5%AE%9D%E5%A4%A7%E7%BA%B2%E9%92%9E.md) | 太上洞玄灵宝大纲钞 | 1,071 | [正统道藏洞玄部/神符类/太上洞玄灵宝大纲钞.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%8E%84%E9%83%A8/%E7%A5%9E%E7%AC%A6%E7%B1%BB/%E5%A4%AA%E4%B8%8A%E6%B4%9E%E7%8E%84%E7%81%B5%E5%AE%9D%E5%A4%A7%E7%BA%B2%E9%92%9E.txt) |
| [太上洞玄灵宝投简符文要诀](translations/main/%E5%A4%AA%E4%B8%8A%E6%B4%9E%E7%8E%84%E7%81%B5%E5%AE%9D%E6%8A%95%E7%AE%80%E7%AC%A6%E6%96%87%E8%A6%81%E8%AF%80.md) | 太上洞玄灵宝投简符文要诀 | 6,840 | [正统道藏洞玄部/神符类/太上洞玄灵宝投简符文要诀.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%8E%84%E9%83%A8/%E7%A5%9E%E7%AC%A6%E7%B1%BB/%E5%A4%AA%E4%B8%8A%E6%B4%9E%E7%8E%84%E7%81%B5%E5%AE%9D%E6%8A%95%E7%AE%80%E7%AC%A6%E6%96%87%E8%A6%81%E8%AF%80.txt) |
| [太上洞玄灵宝素灵真符](translations/main/%E5%A4%AA%E4%B8%8A%E6%B4%9E%E7%8E%84%E7%81%B5%E5%AE%9D%E7%B4%A0%E7%81%B5%E7%9C%9F%E7%AC%A6.md) | 太上洞玄灵宝素灵真符 | 4,176 | [正统道藏洞玄部/神符类/太上洞玄灵宝素灵真符.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%8E%84%E9%83%A8/%E7%A5%9E%E7%AC%A6%E7%B1%BB/%E5%A4%AA%E4%B8%8A%E6%B4%9E%E7%8E%84%E7%81%B5%E5%AE%9D%E7%B4%A0%E7%81%B5%E7%9C%9F%E7%AC%A6.txt) |
| [太上灵宝五符序](translations/main/%E5%A4%AA%E4%B8%8A%E7%81%B5%E5%AE%9D%E4%BA%94%E7%AC%A6%E5%BA%8F.md) | 太上洞玄灵宝五符序 | 30,335 | [正统道藏洞玄部/神符类/太上灵宝五符序.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%8E%84%E9%83%A8/%E7%A5%9E%E7%AC%A6%E7%B1%BB/%E5%A4%AA%E4%B8%8A%E7%81%B5%E5%AE%9D%E4%BA%94%E7%AC%A6%E5%BA%8F.txt) |
| [三洞神符记](translations/main/%E4%B8%89%E6%B4%9E%E7%A5%9E%E7%AC%A6%E8%AE%B0.md) | 三洞神符记 | 6,269 | [正统道藏洞真部/神符类/三洞神符记.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%9C%9F%E9%83%A8/%E7%A5%9E%E7%AC%A6%E7%B1%BB/%E4%B8%89%E6%B4%9E%E7%A5%9E%E7%AC%A6%E8%AE%B0.txt) |
| [上清洞真元经五籍符](translations/main/%E4%B8%8A%E6%B8%85%E6%B4%9E%E7%9C%9F%E5%85%83%E7%BB%8F%E4%BA%94%E7%B1%8D%E7%AC%A6.md) | 上清洞真元经五籍符 | 563 | [正统道藏洞真部/神符类/上清洞真元经五籍符.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%9C%9F%E9%83%A8/%E7%A5%9E%E7%AC%A6%E7%B1%BB/%E4%B8%8A%E6%B8%85%E6%B4%9E%E7%9C%9F%E5%85%83%E7%BB%8F%E4%BA%94%E7%B1%8D%E7%AC%A6.txt) |
| [上清琼宫灵飞六甲左右上符](translations/main/%E4%B8%8A%E6%B8%85%E7%90%BC%E5%AE%AB%E7%81%B5%E9%A3%9E%E5%85%AD%E7%94%B2%E5%B7%A6%E5%8F%B3%E4%B8%8A%E7%AC%A6.md) | 上清琼宫灵飞六甲左右上符 | 3,534 | [正统道藏洞真部/神符类/上清琼宫灵飞六甲左右上符.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%9C%9F%E9%83%A8/%E7%A5%9E%E7%AC%A6%E7%B1%BB/%E4%B8%8A%E6%B8%85%E7%90%BC%E5%AE%AB%E7%81%B5%E9%A3%9E%E5%85%AD%E7%94%B2%E5%B7%A6%E5%8F%B3%E4%B8%8A%E7%AC%A6.txt) |
| [太上洞真经洞章符](translations/main/%E5%A4%AA%E4%B8%8A%E6%B4%9E%E7%9C%9F%E7%BB%8F%E6%B4%9E%E7%AB%A0%E7%AC%A6.md) | 太上洞真经洞章符 | 1,535 | [正统道藏洞真部/神符类/太上洞真经洞章符.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%9C%9F%E9%83%A8/%E7%A5%9E%E7%AC%A6%E7%B1%BB/%E5%A4%AA%E4%B8%8A%E6%B4%9E%E7%9C%9F%E7%BB%8F%E6%B4%9E%E7%AB%A0%E7%AC%A6.txt) |
| [太上秘法镇宅灵符](translations/main/%E5%A4%AA%E4%B8%8A%E7%A7%98%E6%B3%95%E9%95%87%E5%AE%85%E7%81%B5%E7%AC%A6.md) | 太上秘法镇宅灵符 | 1,861 | [正统道藏洞真部/神符类/太上秘法镇宅灵符.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%9C%9F%E9%83%A8/%E7%A5%9E%E7%AC%A6%E7%B1%BB/%E5%A4%AA%E4%B8%8A%E7%A7%98%E6%B3%95%E9%95%87%E5%AE%85%E7%81%B5%E7%AC%A6.txt) |
| [洞真太微黄书天帝君石景金阳素经](translations/main/%E6%B4%9E%E7%9C%9F%E5%A4%AA%E5%BE%AE%E9%BB%84%E4%B9%A6%E5%A4%A9%E5%B8%9D%E5%90%9B%E7%9F%B3%E6%99%AF%E9%87%91%E9%98%B3%E7%B4%A0%E7%BB%8F.md) | 洞真太微黄书天帝君石景金阳素经 | 3,014 | [正统道藏洞真部/神符类/洞真太微黄书天帝君石景金阳素经.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%9C%9F%E9%83%A8/%E7%A5%9E%E7%AC%A6%E7%B1%BB/%E6%B4%9E%E7%9C%9F%E5%A4%AA%E5%BE%AE%E9%BB%84%E4%B9%A6%E5%A4%A9%E5%B8%9D%E5%90%9B%E7%9F%B3%E6%99%AF%E9%87%91%E9%98%B3%E7%B4%A0%E7%BB%8F.txt) |
| [白羽黑翩灵飞玉符](translations/main/%E7%99%BD%E7%BE%BD%E9%BB%91%E7%BF%A9%E7%81%B5%E9%A3%9E%E7%8E%89%E7%AC%A6.md) | 白羽黑翮灵飞玉符 | 1,888 | [正统道藏洞真部/神符类/白羽黑翩灵飞玉符.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%9C%9F%E9%83%A8/%E7%A5%9E%E7%AC%A6%E7%B1%BB/%E7%99%BD%E7%BE%BD%E9%BB%91%E7%BF%A9%E7%81%B5%E9%A3%9E%E7%8E%89%E7%AC%A6.txt) |
| [上清丹天三气玉皇六辰飞纲司命大箓](translations/main/%E4%B8%8A%E6%B8%85%E4%B8%B9%E5%A4%A9%E4%B8%89%E6%B0%94%E7%8E%89%E7%9A%87%E5%85%AD%E8%BE%B0%E9%A3%9E%E7%BA%B2%E5%8F%B8%E5%91%BD%E5%A4%A7%E7%AE%93.md) | 上清丹天三气玉皇六辰飞纲司命大箓 | 1,608 | [正统道藏洞神部/神符类/上清丹天三气玉皇六辰飞纲司命大箓.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%A5%9E%E9%83%A8/%E7%A5%9E%E7%AC%A6%E7%B1%BB/%E4%B8%8A%E6%B8%85%E4%B8%B9%E5%A4%A9%E4%B8%89%E6%B0%94%E7%8E%89%E7%9A%87%E5%85%AD%E8%BE%B0%E9%A3%9E%E7%BA%B2%E5%8F%B8%E5%91%BD%E5%A4%A7%E7%AE%93.txt) |
| [太上无极大道自然真一五称符上经](translations/main/%E5%A4%AA%E4%B8%8A%E6%97%A0%E6%9E%81%E5%A4%A7%E9%81%93%E8%87%AA%E7%84%B6%E7%9C%9F%E4%B8%80%E4%BA%94%E7%A7%B0%E7%AC%A6%E4%B8%8A%E7%BB%8F.md) | 太上无极大道自然真一五称符上经 | 16,174 | [正统道藏洞神部/神符类/太上无极大道自然真一五称符上经.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%A5%9E%E9%83%A8/%E7%A5%9E%E7%AC%A6%E7%B1%BB/%E5%A4%AA%E4%B8%8A%E6%97%A0%E6%9E%81%E5%A4%A7%E9%81%93%E8%87%AA%E7%84%B6%E7%9C%9F%E4%B8%80%E4%BA%94%E7%A7%B0%E7%AC%A6%E4%B8%8A%E7%BB%8F.txt) |
| [太上老君混元三部符](translations/main/%E5%A4%AA%E4%B8%8A%E8%80%81%E5%90%9B%E6%B7%B7%E5%85%83%E4%B8%89%E9%83%A8%E7%AC%A6.md) | 太上老君混元三部符 | 10,416 | [正统道藏洞神部/神符类/太上老君混元三部符.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%A5%9E%E9%83%A8/%E7%A5%9E%E7%AC%A6%E7%B1%BB/%E5%A4%AA%E4%B8%8A%E8%80%81%E5%90%9B%E6%B7%B7%E5%85%83%E4%B8%89%E9%83%A8%E7%AC%A6.txt) |
| [太上老君说益算神符妙经](translations/main/%E5%A4%AA%E4%B8%8A%E8%80%81%E5%90%9B%E8%AF%B4%E7%9B%8A%E7%AE%97%E7%A5%9E%E7%AC%A6%E5%A6%99%E7%BB%8F.md) | 太上老君说益算神符妙经 | 1,473 | [正统道藏洞神部/神符类/太上老君说益算神符妙经.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%A5%9E%E9%83%A8/%E7%A5%9E%E7%AC%A6%E7%B1%BB/%E5%A4%AA%E4%B8%8A%E8%80%81%E5%90%9B%E8%AF%B4%E7%9B%8A%E7%AE%97%E7%A5%9E%E7%AC%A6%E5%A6%99%E7%BB%8F.txt) |
| [无上三元镇宅灵箓](translations/main/%E6%97%A0%E4%B8%8A%E4%B8%89%E5%85%83%E9%95%87%E5%AE%85%E7%81%B5%E7%AE%93.md) | 无上三元镇宅灵箓 | 7,772 | [正统道藏洞神部/神符类/无上三元镇宅灵箓.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%A5%9E%E9%83%A8/%E7%A5%9E%E7%AC%A6%E7%B1%BB/%E6%97%A0%E4%B8%8A%E4%B8%89%E5%85%83%E9%95%87%E5%AE%85%E7%81%B5%E7%AE%93.txt) |

### Celestial hierarchies and cosmology

| Translation | Chinese title | Characters | Source file in dzg2.0 |
|---|---|---:|---|
| [zhenling_weiye_tu](translations/main/zhenling_weiye_tu.md) | 洞玄灵宝真灵位业图 | 9,756 | [正统道藏洞真部/谱箓类/洞玄灵宝真灵位业图.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%9C%9F%E9%83%A8/%E8%B0%B1%E7%AE%93%E7%B1%BB/%E6%B4%9E%E7%8E%84%E7%81%B5%E5%AE%9D%E7%9C%9F%E7%81%B5%E4%BD%8D%E4%B8%9A%E5%9B%BE.txt) |
| [zhongxian_ji_zhenzhong_shu](translations/main/zhongxian_ji_zhenzhong_shu.md) | 元始上真众仙记 | 3,603 | [正统道藏洞真部/谱箓类/元始上真众仙记 枕中书.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%9C%9F%E9%83%A8/%E8%B0%B1%E7%AE%93%E7%B1%BB/%E5%85%83%E5%A7%8B%E4%B8%8A%E7%9C%9F%E4%BC%97%E4%BB%99%E8%AE%B0%20%E6%9E%95%E4%B8%AD%E4%B9%A6.txt) |
| [laojun_kaitian_jing](translations/main/laojun_kaitian_jing.md) | 太上老君开天经 | 2,922 | [正统道藏续道藏/太上老君开天经.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E7%BB%AD%E9%81%93%E8%97%8F/%E5%A4%AA%E4%B8%8A%E8%80%81%E5%90%9B%E5%BC%80%E5%A4%A9%E7%BB%8F.txt) |
| [jiutian_shengshen_zhangjing](translations/main/jiutian_shengshen_zhangjing.md) | 洞玄灵宝自然九天生神章经 | 6,447 | [正统道藏洞玄部/本文类/洞玄灵宝自然九天生神章经.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%8E%84%E9%83%A8/%E6%9C%AC%E6%96%87%E7%B1%BB/%E6%B4%9E%E7%8E%84%E7%81%B5%E5%AE%9D%E8%87%AA%E7%84%B6%E4%B9%9D%E5%A4%A9%E7%94%9F%E7%A5%9E%E7%AB%A0%E7%BB%8F.txt) |
| [duren_jing](translations/main/duren_jing.md) | 灵宝无量度人上品妙经 | 447,561 | [正统道藏洞真部/本文类/灵宝无量度人上品妙经.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%9C%9F%E9%83%A8/%E6%9C%AC%E6%96%87%E7%B1%BB/%E7%81%B5%E5%AE%9D%E6%97%A0%E9%87%8F%E5%BA%A6%E4%BA%BA%E4%B8%8A%E5%93%81%E5%A6%99%E7%BB%8F.txt) |
| [wushang_biyao](translations/main/wushang_biyao.md) | 无上秘要 | 299,455 | [正统道藏太平部/无上秘要.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E5%A4%AA%E5%B9%B3%E9%83%A8/%E6%97%A0%E4%B8%8A%E7%A7%98%E8%A6%81.txt) |

### Commentaries on the Duren jing

| Translation | Chinese title | Characters | Source file in dzg2.0 |
|---|---|---:|---|
| [duren_jing_sizhu](translations/main/duren_jing_sizhu.md) | 元始无量度人上品妙经四注 | 67,633 | [正统道藏洞真部/玉诀类/元始无量度人上品妙经四注.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%9C%9F%E9%83%A8/%E7%8E%89%E8%AF%80%E7%B1%BB/%E5%85%83%E5%A7%8B%E6%97%A0%E9%87%8F%E5%BA%A6%E4%BA%BA%E4%B8%8A%E5%93%81%E5%A6%99%E7%BB%8F%E5%9B%9B%E6%B3%A8.txt) |
| [duren_jing_zhu](translations/main/duren_jing_zhu.md) | 太上洞玄灵宝无量度人上品妙经注 | 52,153 | [正统道藏洞真部/玉诀类/太上洞玄灵宝无量度人上品妙经注.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%9C%9F%E9%83%A8/%E7%8E%89%E8%AF%80%E7%B1%BB/%E5%A4%AA%E4%B8%8A%E6%B4%9E%E7%8E%84%E7%81%B5%E5%AE%9D%E6%97%A0%E9%87%8F%E5%BA%A6%E4%BA%BA%E4%B8%8A%E5%93%81%E5%A6%99%E7%BB%8F%E6%B3%A8.txt) |
| [duren_jing_fa](translations/main/duren_jing_fa.md) | 太上洞玄灵宝无量度人上品经法 | 52,610 | [正统道藏洞真部/玉诀类/太上洞玄灵宝无量度人上品妙经法.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%9C%9F%E9%83%A8/%E7%8E%89%E8%AF%80%E7%B1%BB/%E5%A4%AA%E4%B8%8A%E6%B4%9E%E7%8E%84%E7%81%B5%E5%AE%9D%E6%97%A0%E9%87%8F%E5%BA%A6%E4%BA%BA%E4%B8%8A%E5%93%81%E5%A6%99%E7%BB%8F%E6%B3%95.txt) |

### Encyclopedia

| Translation | Chinese title | Characters | Source file in dzg2.0 |
|---|---|---:|---|
| [yunji_qiqian](translations/main/yunji_qiqian.md) | 云笈七签 | 1,029,504 | [正统道藏太玄部/云笈七签.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E5%A4%AA%E7%8E%84%E9%83%A8/%E4%BA%91%E7%AC%88%E4%B8%83%E7%AD%BE.txt) |

### Foundations: early scriptures, body gods, petitions, alchemy and morality

| Translation | Chinese title | Characters | Source file in dzg2.0 |
|---|---|---:|---|
| [taiping_jing](translations/main/taiping_jing.md) | 太平经 | 221,844 | [正统道藏太平部/太平经.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E5%A4%AA%E5%B9%B3%E9%83%A8/%E5%A4%AA%E5%B9%B3%E7%BB%8F.txt) |
| [taiping_jing_chao](translations/main/taiping_jing_chao.md) | 太平经钞 | 83,098 | [正统道藏太平部/太平经钞.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E5%A4%AA%E5%B9%B3%E9%83%A8/%E5%A4%AA%E5%B9%B3%E7%BB%8F%E9%92%9E.txt) |
| [shangqing_dadong_zhenjing](translations/main/shangqing_dadong_zhenjing.md) | 上清大洞真经 | 36,353 | [正统道藏洞真部/本文类/上清大洞真经.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%9C%9F%E9%83%A8/%E6%9C%AC%E6%96%87%E7%B1%BB/%E4%B8%8A%E6%B8%85%E5%A4%A7%E6%B4%9E%E7%9C%9F%E7%BB%8F.txt) |
| [huangting_neijing_yujing_zhu_bai_lvzhong](translations/main/huangting_neijing_yujing_zhu_bai_lvzhong.md) | 黄庭内景玉经注 | 25,516 | [正统道藏洞玄部/玉诀类/黄庭内景玉经注（唐白履忠）.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%8E%84%E9%83%A8/%E7%8E%89%E8%AF%80%E7%B1%BB/%E9%BB%84%E5%BA%AD%E5%86%85%E6%99%AF%E7%8E%89%E7%BB%8F%E6%B3%A8%EF%BC%88%E5%94%90%E7%99%BD%E5%B1%A5%E5%BF%A0%EF%BC%89.txt) |
| [chisongzi_zhangli](translations/main/chisongzi_zhangli.md) | 赤松子章历 | 63,635 | [正统道藏洞玄部/表奏类/赤松子章历.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%8E%84%E9%83%A8/%E8%A1%A8%E5%A5%8F%E7%B1%BB/%E8%B5%A4%E6%9D%BE%E5%AD%90%E7%AB%A0%E5%8E%86.txt) |
| [sandong_zhunang](translations/main/sandong_zhunang.md) | 三洞珠囊 | 76,525 | [正统道藏太平部/三洞珠囊.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E5%A4%AA%E5%B9%B3%E9%83%A8/%E4%B8%89%E6%B4%9E%E7%8F%A0%E5%9B%8A.txt) |
| [daojiao_yishu](translations/main/daojiao_yishu.md) | 道教义枢 | 40,181 | [正统道藏太平部/道教义枢.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E5%A4%AA%E5%B9%B3%E9%83%A8/%E9%81%93%E6%95%99%E4%B9%89%E6%9E%A2.txt) |
| [xuantian_shangdi_qisheng_lu](translations/main/xuantian_shangdi_qisheng_lu.md) | 玄天上帝启圣录 | 68,041 | [正统道藏洞神部/记传类/玄天上帝启圣录.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%A5%9E%E9%83%A8/%E8%AE%B0%E4%BC%A0%E7%B1%BB/%E7%8E%84%E5%A4%A9%E4%B8%8A%E5%B8%9D%E5%90%AF%E5%9C%A3%E5%BD%95.txt) |
| [zhenwu_benzhuan_shenzhou_miaojing_zhu](translations/main/zhenwu_benzhuan_shenzhou_miaojing_zhu.md) | 太上说玄天大圣真武本传神咒妙经注 | 53,485 | [正统道藏洞神部/玉诀类/太上说玄天大圣真武本传神咒妙经注.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E6%B4%9E%E7%A5%9E%E9%83%A8/%E7%8E%89%E8%AF%80%E7%B1%BB/%E5%A4%AA%E4%B8%8A%E8%AF%B4%E7%8E%84%E5%A4%A9%E5%A4%A7%E5%9C%A3%E7%9C%9F%E6%AD%A6%E6%9C%AC%E4%BC%A0%E7%A5%9E%E5%92%92%E5%A6%99%E7%BB%8F%E6%B3%A8.txt) |
| [zhouyi_cantong_qi_fahui](translations/main/zhouyi_cantong_qi_fahui.md) | 太玄部 | 74,187 | [正统道藏太玄部/周易参同契发挥.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E5%A4%AA%E7%8E%84%E9%83%A8/%E5%91%A8%E6%98%93%E5%8F%82%E5%90%8C%E5%A5%91%E5%8F%91%E6%8C%A5.txt) |
| [taishang_ganying_pian](translations/main/taishang_ganying_pian.md) | 太上感应篇 | 105,300 | [正统道藏太清部/太上感应篇.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%81%93%E8%97%8F/%E6%AD%A3%E7%BB%9F%E9%81%93%E8%97%8F%E5%A4%AA%E6%B8%85%E9%83%A8/%E5%A4%AA%E4%B8%8A%E6%84%9F%E5%BA%94%E7%AF%87.txt) |

## Contents of `translations/handbooks/`

| Translation | Chinese title | Characters | Source file in dzg2.0 |
|---|---|---:|---|
| [The Hidden Classic of Taibai: Divine Devices for Mastering the Enemy](translations/handbooks/taibai_yinjing.md) | 神机制敌太白阴经 | 73,773 | [兵家/神机制敌太白阴经.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E5%AD%90%E8%97%8F/%E5%85%B5%E5%AE%B6/%E7%A5%9E%E6%9C%BA%E5%88%B6%E6%95%8C%E5%A4%AA%E7%99%BD%E9%98%B4%E7%BB%8F.txt) |
| [The Tiger Seal Classic](translations/handbooks/huqian_jing.md) | 虎钤经 | 84,812 | [兵家/虎钤经.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E5%AD%90%E8%97%8F/%E5%85%B5%E5%AE%B6/%E8%99%8E%E9%92%A4%E7%BB%8F.txt) |
| [The Dunjia Classic of Talismanic Response](translations/handbooks/dunjia_fuying_jing.md) | 遁甲符应经 | 11,972 | [术数/遁甲符应经.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E6%98%93%E8%97%8F/%E6%9C%AF%E6%95%B0/%E9%81%81%E7%94%B2%E7%AC%A6%E5%BA%94%E7%BB%8F.txt), lines 3–end |
| [Dunjia Explained](translations/handbooks/dunjia_yanyi.md) | 遁甲演义 | 41,956 | [术数/遁甲演义.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E6%98%93%E8%97%8F/%E6%9C%AF%E6%95%B0/%E9%81%81%E7%94%B2%E6%BC%94%E4%B9%89.txt), lines 14–end |
| [The Great Compendium of Qimen Dunjia](translations/handbooks/qimen_tongzong.md) | 奇门遁甲统宗 | 48,052 | [术数/奇门遁甲统宗.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E6%98%93%E8%97%8F/%E6%9C%AF%E6%95%B0/%E5%A5%87%E9%97%A8%E9%81%81%E7%94%B2%E7%BB%9F%E5%AE%97.txt) |

## Contents of `translations/novels/`

| Translation | Chinese title | Characters | Source file in dzg2.0 |
|---|---|---:|---|
| [Unofficial History of the Female Immortals](translations/novels/nvxian_waishi.md) | 女仙外史 | 552,353 | [小说/女仙外史.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%9B%86%E8%97%8F/%E5%B0%8F%E8%AF%B4/%E5%A5%B3%E4%BB%99%E5%A4%96%E5%8F%B2.txt), lines 3–end |
| [Investiture of the Gods](translations/novels/fengshen_yanyi.md) | 封神演义 | 583,151 | [演义/封神演义.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%9B%86%E8%97%8F/%E6%BC%94%E4%B9%89/%E5%B0%81%E7%A5%9E%E6%BC%94%E4%B9%89.txt), lines 56–end |
| [Journey to the West Continued](translations/novels/xu_xiyouji.md) | 续西游记 | 461,114 | [小说/西游记补.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%9B%86%E8%97%8F/%E5%B0%8F%E8%AF%B4/%E8%A5%BF%E6%B8%B8%E8%AE%B0%E8%A1%A5.txt), lines 401–end |
| [A Supplement to the Journey to the West](translations/novels/xiyoubu.md) | 西游补 | 44,349 | [小说/西游记补.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%9B%86%E8%97%8F/%E5%B0%8F%E8%AF%B4/%E8%A5%BF%E6%B8%B8%E8%AE%B0%E8%A1%A5.txt), lines 2–400 |
| [Journey to the East: The Eight Immortals](translations/novels/dongyouji.md) | 东游记 | 44,538 | [小说/四游记.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%9B%86%E8%97%8F/%E5%B0%8F%E8%AF%B4/%E5%9B%9B%E6%B8%B8%E8%AE%B0.txt), lines 6–359 |
| [Journey to the South: Huaguang](translations/novels/nanyouji.md) | 南游记 | 45,550 | [小说/四游记.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%9B%86%E8%97%8F/%E5%B0%8F%E8%AF%B4/%E5%9B%9B%E6%B8%B8%E8%AE%B0.txt), lines 360–515 |
| [Journey to the West (Yang Zhihe's short version)](translations/novels/xiyouji_yang.md) | 西游记 | 67,531 | [小说/四游记.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%9B%86%E8%97%8F/%E5%B0%8F%E8%AF%B4/%E5%9B%9B%E6%B8%B8%E8%AE%B0.txt), lines 516–965 |
| [Journey to the North: The Perfected Warrior](translations/novels/beiyouji.md) | 北游记 | 46,610 | [小说/四游记.txt](https://github.com/qinxiaozhi/dzg2.0/blob/42f8944f29cdb954fd838f4e558441250f0fcc70/%E9%9B%86%E8%97%8F/%E5%B0%8F%E8%AF%B4/%E5%9B%9B%E6%B8%B8%E8%AE%B0.txt), lines 966–end |

## Running the pipeline

### Requirements

- Python 3.10 or later and the Anthropic Python SDK (`pip install anthropic`).
- A clone of [dzg2.0](https://github.com/qinxiaozhi/dzg2.0) beside this repository. `texts.json` reads the scriptures from `../dzg2.0/道藏`, the war manuals from `../dzg2.0/子藏`, the Dunjia books from `../dzg2.0/易藏` and the novels from `../dzg2.0/集藏`:

  ```
  parent/
    dzg2.0/
    daozang-selection-english/   (this repository)
  ```

- An Anthropic API key, either in the `ANTHROPIC_API_KEY` environment variable or in `~/.config/anthropic/translation_key.txt`. The `--key-file` option takes another path.

### Files

| File | Purpose |
|---|---|
| `translate.py` | the pipeline: chunking, batch submission, collection, assembly and cost report |
| `texts.json` | the named sets of source texts, as paths relative to `root`, or to one of the named `roots` if the entry has its own `root`. An entry may limit a text to a line range (`start_line`/`end_line`), set its `title`, choose a prompt with `style` and a list of names with `names`, or match several files with `glob` |
| `glossary.md` | fixed renderings, sent with the instructions in every request |
| `styles/` | the prompts for texts with a `style`. They replace the instructions in `translate.py`: `voice.md`, then `<style>.md`, then `names/<names>.md` if the entry has `names` |
| `repairs/` | scripts that restore damaged characters of a source in its prepared chunks |
| `translations/main/`, `translations/handbooks/`, `translations/novels/` | the assembled translations, one Markdown file per text |
| `curated/` | the individually made translations (Writ of the Three Sovereigns, the Xuannü dossier with its charts in `curated/img/`) and the sayings collection, not produced by the pipeline |
| `work/` | chunks, raw per-chunk output and the manifest (not tracked by git) |
| `build_site.py`, `site_assets/`, `site_titles.json` | the reading-site generator, its stylesheet, script and icon, and the English and Chinese titles shown in the library |
| `.github/workflows/pages.yml` | builds the site and deploys it to GitHub Pages on every push to `main` |

### Commands

Run every command as `python -I -X utf8 translate.py <command>`. `-X utf8` is needed on Windows consoles.

```
prepare SET...                       split the texts of the given sets into chunks and print a cost estimate
submit SET... --tag T [--model M] [--effort E] [--only STATES] [--dry-run]
                                     send every chunk that has no result yet for tag T as Message Batches
status --tag T                       show the batches of tag T and the count of chunks in each state
collect --tag T                      download the results of finished batches
assemble SET... --tag T              join finished chunks into translations/T/<text id>.md
cost --tag T                         sum the billed usage of tag T at batch prices
```

The defaults are model `claude-sonnet-5-5` and effort `medium`. The `--tag` keeps separate runs apart, for example two models on the same texts.

### A typical run

```
python -I -X utf8 translate.py prepare thunder
python -I -X utf8 translate.py submit thunder --tag main
python -I -X utf8 translate.py status --tag main
python -I -X utf8 translate.py collect --tag main
python -I -X utf8 translate.py assemble thunder --tag main
```

### Chunk states

`collect` gives each chunk one of these states:

| State | Meaning |
|---|---|
| `done` | translated |
| `empty` | the response contained no text |
| `wrong_language` | more than 19% of the letters in the output are Chinese characters |
| `copied_source` | (style `tales` only) a line has at least 8 Chinese characters and no Latin letters. Table rows and lines that start with a parenthesis are not checked |
| `stray_text` | (style `tales` only) the output talks about the translation itself, or has a `## ` heading marked "(continued)" or one with no Chinese in it or on the line below |
| `truncated` | the response reached `max_tokens` |
| `refused` | the model declined the request |
| `errored`, `expired`, `canceled` | the batch request did not complete |

To resend chunks in particular states, optionally with another model or effort:

```
python -I -X utf8 translate.py submit thunder --tag main --only empty,wrong_language,truncated,errored --effort low
```

Chunks that are not `done` appear in the assembled file as a marked placeholder.

## Reading site

`build_site.py` turns `translations/main/`, `translations/handbooks/`, `translations/novels/` and `curated/` into a static website in `site/` (not tracked by git):

```
pip install markdown
python -I -X utf8 build_site.py
python -m http.server --directory site
```

- The library page lists every text by group. Each text has a contents page and one page per scroll or chapter. Consecutive chunks of the same scroll are joined, and scrolls longer than 150,000 characters are split into parts at their section headings.
- The ☆ beside a paragraph bookmarks it. The bookmarks page lists all bookmarks with notes, and exports or imports them as a JSON file.
- The last-read paragraph of each text is remembered and offered as a "Continue" link on the library and contents pages.
- Bookmarks and reading positions are stored in the browser's `localStorage`.
- Colours follow the system light or dark setting.

## License

GNU General Public License v3.0, the license of the source corpus. See [LICENSE](LICENSE).
