class Solution:
    def fullJustify(self, words: list[str], maxWidth: int) -> list[str]:
        final=[]
        line=[]
        width=0
        i=0
        n=len(words)
        while i<n:
            if width +len(line)+len(words[i])>maxWidth:
                total_space=maxWidth-width
                gaps=len(line)-1
                if gaps==0:
                    final.append(line[0]+" "*(total_space))
                else:
                    word_space,extra_space=divmod(total_space,gaps)
                    res=[]
                    for j in range(gaps):
                        res.append(line[j])
                        space=word_space +(1 if j<extra_space else 0)
                        res.append(" "*(space))
                    res.append(line[-1])
                    final.append("".join(res))
                width=0
                line=[]
            width+=len(words[i])
            line.append(words[i])
            i+=1

        last_line=" ".join(line)
        final.append(last_line+" "*(maxWidth-len(last_line)))
        return final