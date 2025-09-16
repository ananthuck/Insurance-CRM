from django.urls import path
from .import views

urlpatterns = [
    #home
    path('', views.loginpg, name='loginpg'),
    path('loginfun', views.loginfun, name='loginfun'),


    path('adminhome', views.adminhome, name='adminhome'),
    path('addagent', views.addagent, name='addagent'),
    path('checkusername/', views.checkusername, name='checkusername'),
    path('checkemail/', views.checkemail, name='checkemail'),
    path('checkphone/', views.checkphone, name='checkphone'),
    path('viewagent/', views.viewagent, name='viewagent'),
    path('editagent/<int:agent_id>/', views.editagent, name='editagent'),
    path('editcheckusername/', views.editcheckusername, name='checkusername'),
    path('editcheckemail/', views.editcheckemail, name='editcheckemail'),
    path('editcheckphone/', views.editcheckphone, name='editcheckphone'),
    path('deleteagent/<int:agent_id>/', views.deleteagent, name='deleteagent'),
    path('addcampaign/', views.addcampaign, name='addcampaign'),
    path('viewcampaign/', views.viewcampaign, name='viewcampaign'),
    path('editcampaign/<int:pk>/', views.editcampaign, name='editcampaign'),
    path('deletecampaign/<int:pk>/', views.deletecampaign, name='deletecampaign'),



    path('logoutuser', views.logoutuser, name='logoutuser'),
]