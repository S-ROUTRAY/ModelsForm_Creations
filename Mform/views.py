from django.shortcuts import render
from Mform.forms import *
from django.http import HttpResponse
# Create your views here.

def insert_topic_by_MF(request):
    ETMFO=TopicModelForm()
    d={'ETMFO':ETMFO}
    if request.method=='POST':
        TDFDO=TopicModelForm(request.POST)
        if TDFDO.is_valid():
            TDFDO.save() # direct validate and save the data into the model
            return HttpResponse('created')
        else:
            return HttpResponse('invalid')
        
    return render(request,'insert_topic_by_MF.html',d)

def insert_Webpage_by_MF(request):
    EWMFO=WebpageModelForm()
    
    d={'EWMFO':EWMFO}
    if request.method=='POST':
        WMFDO=WebpageModelForm(request.POST)
        if WMFDO.is_valid():
            WMFDO.save()
            return HttpResponse('created')
        else:
            return HttpResponse('invalid')
    return render(request,'insert_Webpage_by_MF.html',d)

def insert_AccessRecord_by_MF(request):
    EARMFO=AccessRecordModelForm()
    
    d={'EARMFO':EARMFO}
    if request.method=='POST':
        ARMFDO=AccessRecordModelForm(request.POST)
        if ARMFDO.is_valid():
            ARMFDO.save()
            return HttpResponse('created')
        else:
            return HttpResponse('invalid')
    return render(request,'insert_AccessRecord_by_MF.html',d)