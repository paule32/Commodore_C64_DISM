"""758/759: actual NumPy MLP, BCE/backprop, reproducible training."""
import numpy as np

def sigmoid(x):return 1/(1+np.exp(-np.clip(x,-40,40)))

class Network:
    def __init__(self,params=None):
        rng=np.random.default_rng(762)
        self.params=params if params is not None else [rng.normal(0,.35,(8,12)),np.zeros(12),rng.normal(0,.35,(12,6)),np.zeros(6),rng.normal(0,.35,(6,1)),np.zeros(1)]
    def forward(self,x):
        w,b,v,c,u,d=self.params
        h=np.tanh(x@w+b);g=np.tanh(h@v+c);p=sigmoid(g@u+d)
        return h,g,p
    def predict(self,x):return self.forward(np.atleast_2d(x))[-1].ravel()
    def train(self,x,y,epochs=400,lr=.08):
        x=np.asarray(x,float);y=np.asarray(y,float).reshape(-1,1)
        if x.ndim!=2 or x.shape[1]!=8 or len(x)!=len(y) or set(y.ravel())!={0.,1.}:raise ValueError('Positive und negative Beispiele erforderlich.')
        if not 1<=epochs<=2000:raise ValueError('Epochen: 1 bis 2000.')
        # Balanced class weighting, full-batch gradient descent.
        sample=np.where(y==1,.5/max(1,np.sum(y==1)),.5/max(1,np.sum(y==0)))
        def loss(p):return float(-np.sum(sample*(y*np.log(np.clip(p,1e-9,1))+(1-y)*np.log(np.clip(1-p,1e-9,1)))))
        initial=loss(self.forward(x)[-1])
        for _ in range(epochs):
            w,b,v,c,u,d=self.params;h,g,p=self.forward(x)
            dp=(p-y)*sample;dg=(dp@u.T)*(1-g*g);dh=(dg@v.T)*(1-h*h)
            grads=[x.T@dh,dh.sum(0),h.T@dg,dg.sum(0),g.T@dp,dp.sum(0)]
            self.params=[a-lr*b for a,b in zip(self.params,grads)]
        return initial,loss(self.forward(x)[-1])
