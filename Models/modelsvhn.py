from torch import  nn


class Model_svhn(nn.Module):

    
     def __init__(self):
        super(Model_svhn, self).__init__()
        self.features=nn.Sequential(
            nn.Conv2d(3, 100, kernel_size=5,padding=2),  #1
            nn.BatchNorm2d(100),
            nn.ReLU(),
            nn.MaxPool2d(kernel_size=2, stride=2), #2
            nn.Conv2d(100, 240, kernel_size=5,padding=1),  #3
            nn.BatchNorm2d(240),
            nn.ReLU(),
            nn.MaxPool2d(kernel_size=2, stride=2), #4
            nn.Conv2d(240, 256, kernel_size=5,padding=1),  #5
            nn.BatchNorm2d(256),
            nn.ReLU(),
            nn.MaxPool2d(kernel_size=2, stride=2), #6
            nn.Dropout2d(),
            nn.Conv2d(256, 12, kernel_size=2,padding=4),  #7
            nn.BatchNorm2d(12),
            nn.ReLU(),
            nn.MaxPool2d(kernel_size=3, stride=2), #8
        #nn.Conv2d(in_channels=3, out_channels=6, kernel_size=5),
        #nn.ReLU(),
        #nn.MaxPool2d(kernel_size=2, stride=2),
        #nn.Conv2d(in_channels=6, out_channels=24, kernel_size=5),
        #nn.ReLU(),
        #nn.MaxPool2d(kernel_size=2, stride=2),
        #nn.Conv2d(in_channels=24, out_channels=12, kernel_size=1, padding=2),
        #nn.ReLU(),
        #nn.MaxPool2d(kernel_size=3, stride=2),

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
         return x