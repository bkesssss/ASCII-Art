"""A Bouquet in White | Run in VS Code. Click to blink, R to replay."""
import base64
import math
import time
import tkinter as tk
import zlib

# Compressed grayscale character maps keep the illustration self-contained.
ART = {
    'figure': (
        'c-rlni;m+q3`GOfvL#ZF|Nq<al9DVdPP;`Bd5SIvNHQKTeCG14+1Km0{kDH+EcP?WDEI?ruhqP#pT&3_`@Xx2>9_lS'
        'c#1y)GLi@4-V7>w!3HDD?ML_lr0jP$A_fl=eGh1fk0R^iq=`Bupn{l2!0rwX&OlY}gX5z<Z<H!z2ynO=9U(aQ+%7st'
        '&lP|uk|AA0H@G|ay{hYWijgDjjTF}?K9u~dY97QalKDYPw{way$yZQPF9iYY^bBY`P<$x)OoxiuD7_Gx3F)DlN>Pw('
        '3Qzc+S(v0cW+sudVQR_@22!AtNK3~9f|4e5iasZFp-xF%%udQ4r71|V`SpTQ0B1~;V&jzW-zbfg;B~)~3(Gkri`@|^'
        'qiL$w)#Epmno%sVEZu%z?s=9v<n}=15uC@Z$CXj8vG7|ki>j+R5AmXS69bY*GAm{3);P)AEmCXc9uakQcuGa8{SrP8'
        'rX^c@_km1I#<&Dcr3M@h5xt&slK>S&l&3uymJ}W>N=$*%>30j!Aa!Y9&$+1^U6AKH-|M<zwYN*82HgJyrxQT~B}Bk&'
        'nnxZkC+V7)N1ouM<Dfk<MvPkvgQCfkhRGB0iHMV;>79@FWit$l*2Wqh$#-&EZH~nEj`uyCxK7in>%4SAaykk-nU!R='
        'y9rUEj-NuEr<YGl$7UnDfXZkmNNMUrW4Ui~x+gd>sq5|=OA3*$uE$A(?DVzX$2LzbpFm}>z!(BKB{?v&)0p*Wmohwa'
        'YfF8PdV*613#^uUqOf5Wo`$59lSTjy`~7M`Nh5RbFR)`IZNZta;h&tV_s+2Cv)fBMtnt?{O}5Ip6I9CC({fhQ7L*W_'
        '{Q0APvO`O&XA|;@DNTRJddX5zNp`nwJQ?etye^6A3T!U}%oh3@FEKD3;Vq6)GE7%7uP{_OWmaat-E%I9QEa&%#1uI_'
        '+mJ7tQ;=TpLC^&;Y7c+Qbfc901BVU)l)_1$IJfZq47x2y!l;#=fheYLfdekzaelimshTy(adIRQ3d&|@NRs7>S6Knd'
        'IA7Y#E_(9!>*iQE?R?ue5gTAL`(D<2-SOM8qqu|?)c59cNoX`2Y`s8ygKPmHQ+<{%95{rQ@82#=mKo5}<Iyl?Fwi|F'
        'Ksomlh>Xhn{phqtq$kMzkS0YRQqDP2xP!!s6e#9ua`zHW#{3~G5j=^<ikdRF$#$Hsq`^#n8>s*($CNv%-xhFc!iy&h'
        'i$wBLifrj1WlWpg_zYOCF;Ed4oioRMTQQ2zCSC+#E{Ti4+NdcGj&LjX4Ypwk=|wd#ISrt0TfiAY1e*~SIFfB+Bh7zx'
        'Et~U=H`&O1a%R7Mf2t>f4^^JZnYo`O_L4aqFrsWtoY8$fKp96~C0n@FsN-6m+9G_?RnueUfingAcD5gT=FVxdW_9n0'
        '6;HZmG;yY{%1P3z|L{<;a4OyLMS(gMbGi|9C`{n|rj)ief-{yxcwR}CPFk7Ln~ditsRAP>=dW^VU3|f70&1LGs^d@b'
        '1{KGTr{D3<7mV{on@}#ro+|Hg<Q%-6E{?AyOK->vI3XzhE|7A2Zu}6HQwW^r4`m6bf~M(Yu5<E7&ThH9)>z4Dc5at('
        'Bs!VLt7R1?Ky$wO`Bym+(JRkwgw*Eb*2C{O<CRkb`t^Wm>c`e{<{Y0n*9tjjRO6g^-#8z{{70M*Vvd}R>A%Q%Y5G5e'
        'voekC=sH9_lj@f5<ySdz`N4GmJ3Xhu^q|`lf9Okdfb!aoIm<csq07K=nMBfKpe4PzedZjtCSE!!&EwrXc3$0n5%eKY'
        '9qxEqF5}EO)YE#)Vp7AL<$UM7uJJb7m9?ewW?ttv&N*V&rqhIZJAM8I=qg1O^R`T;8>1WeHInKy-&c?G|JB7?&I#1k'
        ')UvS5=eA7L6*=Fzy|dMOo?1SPxKdQARR6}1$KU1kKeImp7_hkp'
    ),
    'flowers': (
        'c-rll$#UZ`3`BVuVh8{KZ_}WhoMz6#q|kD?XxWG7#zIhQjYgx<Xfzs)Mx)VaG#ZUYqtR$I`fW;!{2w@v=;@3Xp`_|3'
        '-7=gR%g<NRD%v8%kcOGonn<G!XT--eV__2B%;HYGNw8$c9|(UxUDNr5uxdKNL6xn<7Q}ywlQ`=ql<~fuic}P4yc^$G'
        'i-oHzoE3qW+rskwx^hID1TPm+E?zSNp}LzU?ht&o*8_iimxoljnUNky(@FqT6#ju1<c<I9`5CNWxz%He&qz<E>nQqC'
        '-eTIk-!~M^(u76r+`fcJ<Gs*H;?yTBkOTQLD1}$N!CE**ZmgA(B9^Y^3u$Wb_4S=pLrvk|#>M7fGPL=+c%z4gt;z=X'
        '*9+c^!}i|D#4YHRk!pcT$1P+gX_rkCY^We9JH=7)9t)*((5BF*L?XIu?s|$8!55RI2snx=s*Nfeob5A%U_wIG!?@as'
        'pzzD8g56RYjY<-kMQR0EJ_6F?4x!p=q|?lYRKFq9*v`WAv^#Mwdq5M}2uLI+>IXd@wbcp}P4ojQMTtEgH!$L1Vrq8g'
        'ctDR~$SX5ZRH*iLl;E@<J7Fd;Rr^6+P_IHl&xe^{7VUc4#F-s-!b}`CjaOf3qGiHNYcO;CON{=Gj3mMCiKVpVyc;?O'
        '4^pr0+4*UWRfiXD&G;NZFog7f0Coov6n!-3j0bZ?Z_pa#{dtbm+R|qX`8>*5qtR$I8jVJO*B8x{AjA'
    ),
    'arm': (
        'c-rmMy$*vg3`Jqag70<S|82{US`n#*t+CYe4Ggdx1v}FO000000000000000;IFmxu9dD#ONx!Na%uAtFQr3M@6P)p'
        '&5@xI=hDkT9(v+ksJ@n_L)*?NS{wiC*HX#O><ZUq^ZqH~F)PO{ee|^P>3O_f=6MN^y+h-kuIKkxrMf6Qjy7xDP?kOi'
        't^@0-lC*l&0s#O3P|*`J8V-y'
    ),
    'hand': (
        'c-rmO(G7qw2nE1?TfqIdRU20@q492lmq%$B0{{R3000000RH6MB4uUd7Afb^Kj#_q7S+Dal{5S2%$0L&(P!_m*CU$O'
        'S(*2DG`lZR)iGbqhaRzBX0%`RTpSGm0Pu+mfi?t='
    ),
}

WIDTH, HEIGHT = 168, 82
RAMP = " .,:;i!+x*oO#%@"
PALETTE = ["#%02x%02x%02x" % (v, v, v) for v in range(0, 256, 17)]


def ease(x):
    x = min(1, max(0, x))
    return x*x*(3-2*x)


def unpack(encoded):
    raw = zlib.decompress(base64.b85decode(encoded))
    return [(i % WIDTH, i // WIDTH, value) for i, value in enumerate(raw) if value]


class Bouquet:
    def __init__(self, root):
        self.root = root
        root.title("A Bouquet in White")
        root.geometry(f"{min(840,root.winfo_screenwidth()-48)}x"
                      f"{min(780,root.winfo_screenheight()-90)}")
        self.canvas = tk.Canvas(root, bg="black", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.layers = {key: unpack(value) for key, value in ART.items()}
        self.figure = bytearray(WIDTH*HEIGHT)
        for x,y,value in self.layers["figure"]:
            self.figure[y*WIDTH+x] = value
        self.gaze = [0.,0.]
        self.target = [0.,0.]
        self.last = time.monotonic()
        self.size = None
        self.replay()
        self.canvas.bind("<Motion>", self.aim)
        self.canvas.bind("<Leave>", lambda e: self.target.__setitem__(slice(None),[0.,0.]))
        self.canvas.bind("<Button-1>", self.blink)
        root.bind("r", self.replay)
        root.bind("R", self.replay)
        root.bind("<Escape>", lambda e: root.destroy())
        self.canvas.after_idle(self.tick)

    def replay(self, event=None):
        self.start = time.monotonic()
        self.blink_time = -100.
        self.pending = 0

    def blink(self, event):
        self.pending += 1

    def aim(self, event):
        center_x = self.left + 289/600*WIDTH*self.cell
        center_y = self.top + 138/510*HEIGHT*self.line
        self.target = [max(-1,min(1,(event.x-center_x)/(self.cell*39))),
                       max(-1,min(1,(event.y-center_y)/(self.line*19)))]

    def layout(self, width, height):
        self.cell = max(.5,min(width/(WIDTH+6),height/((HEIGHT+3)*1.74)))
        self.line = self.cell*1.74
        self.left = (width-WIDTH*self.cell)/2
        self.top = (height-HEIGHT*self.line)/2
        self.font = ("Consolas",-max(2,round(self.cell*1.55)),"bold")
        self.canvas.delete("all")
        self.cache = bytearray([255])*(WIDTH*HEIGHT)
        self.items = {}

    def eyes(self, grid, opening):
        # Draw each eye inside its almond-shaped lids. Coordinates are in art space.
        for cx,cy,wide in [(261,139,17),(319,131,14)]:
            for y in range(int((cy-13)*HEIGHT/510),int((cy+14)*HEIGHT/510)+1):
                for x in range(int((cx-wide-4)*WIDTH/600),int((cx+wide+4)*WIDTH/600)+1):
                    px=(x+.5)*600/WIDTH-cx
                    py=(y+.5)*510/HEIGHT-cy + px*.12
                    u=px/wide
                    if abs(u)>=1: continue
                    arch=(1-u*u)**.7
                    top=1-6.5*arch*opening
                    bottom=1+5.8*arch*opening
                    if top-3.1 <= py <= top:
                        value=2
                    elif top < py <= bottom:
                        distance=math.hypot(px-self.gaze[0]*5,py-self.gaze[1]*2)
                        value=2 if distance<4 else 6 if distance<6.6 else 15
                    else: continue
                    grid[y*WIDTH+x]=value

    def composite(self,grid,key,dx,dy):
        for x,y,value in self.layers[key]:
            x+=dx
            y+=dy
            if 0<=x<WIDTH and 0<=y<HEIGHT:
                grid[y*WIDTH+x]=value

    def render(self,grid):
        for i,v in enumerate(grid):
            if v==self.cache[i]: continue
            self.cache[i]=v
            item=self.items.get(i)
            if not v:
                if item: self.canvas.itemconfigure(item,text="")
                continue
            x,y=i%WIDTH,i//WIDTH
            # Stable variation gives pale fabric, curls and petals different textures.
            grain=((x*37+y*61+x*y*3)%7)-3
            glyph=RAMP[max(1,min(14,round(v*.74)+grain))]
            if item:
                self.canvas.itemconfigure(item,text=glyph,fill=PALETTE[v])
            else:
                self.items[i]=self.canvas.create_text(self.left+(x+.5)*self.cell,
                    self.top+(y+.5)*self.line,text=glyph,fill=PALETTE[v],font=self.font)

    def tick(self):
        now=time.monotonic()
        age=now-self.start
        size=(self.canvas.winfo_width(),self.canvas.winfo_height())
        if size!=self.size:
            self.layout(*size)
            self.size=size
        follow=1-math.exp(-8*(now-self.last))
        self.last=now
        for i in range(2):
            self.gaze[i]+=(self.target[i]-self.gaze[i])*follow
        if self.pending and now-self.blink_time>=1.35:
            self.pending-=1
            self.blink_time=now
        elapsed=now-self.blink_time
        opening=1-ease(elapsed/.36) if elapsed<.36 else ease((elapsed-.56)/.79)
        grid=self.figure.copy()
        self.eyes(grid,opening)
        # Flowers enter from outside the frame and both hands close around the wrap.
        offer=ease((age-1.15)/2.2)
        catch=ease((age-2.58)/.87)
        self.composite(grid,"flowers",round(79*(1-offer)),round(57*(1-offer)))
        self.composite(grid,"arm",round(-4*(1-catch)),round(2*(1-catch)))
        self.composite(grid,"hand",round(3*(1-catch)),round(2*(1-catch)))
        if age<1.7:
            for i,v in enumerate(grid):
                if not v: continue
                x,y=i%WIDTH,i//WIDTH
                arrival=.013*y+.003*abs(x-76)+((x*19+y*29)%17)*.006
                light=ease((age-arrival)/.32)
                grid[i]=round(v*light)
        self.render(grid)
        self.canvas.after(28,self.tick)


if __name__ == "__main__":
    window=tk.Tk()
    Bouquet(window)
    window.mainloop()

