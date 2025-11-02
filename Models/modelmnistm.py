from torch import  nn




class Model_mnistm(nn.Module):

    
     def __init__(self):
        super(Model_mnistm, self).__init__()
        self.features=nn.Sequential(
          
        nn.Conv2d(in_channels=3, out_channels=6, kernel_size=5),
        nn.ReLU(),
        nn.MaxPool2d(kernel_size=2, stride=2),
        nn.Conv2d(in_channels=6, out_channels=12, kernel_size=5),
        nn.ReLU(),
        nn.MaxPool2d(kernel_size=2, stride=2),
        )
        
        self.classification=nn.Sequential(
            nn.Flatten(),  #500*192
            nn.Linear(12*4*4, 10),
            nn.Softmax(dim=1),
             #nn.Linear(50, 100),
            #nn.ReLU(),
            #nn.Dropout(),
            #nn.Linear(50, 10)
        )
      
     def forward(self, x):
    
         x=self.features(x)
         x=self.classification(x)
    
         r