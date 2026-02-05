from django.urls import path
from .import views


urlpatterns=[
    path('',views.home,name='home'),
    path('login1',views.login1,name='login1'),
    path('contactus',views.contactus,name='contactus'),
    path('login3',views.login3,name='login3'),
    path('admindashboard',views.admindashbaord,name='admindashboard'),
    path('add_agent',views.add_agent,name='add_agent'),
    path('add_agentdb',views.add_agentdb,name='add_agentdb'),
    path('view_agent',views.view_agent,name='view_agent'),
    path('agent_moredetail/<int:id>/',views.agent_moredetail,name='agent_moredetail'),
    path('back',views.back,name='back'),
    path('collected-client/<int:agent_id>/',views.agent_collectedclient, name='agent_collectedclient'),
    path('client-detail/<int:client_id>/',views.agent_clientdetail, name='agent_clientdetail'),
    path('back_agentclient',views.back_agentclient,name='back_agentclient'),
    path('edit_agent/<int:id>/', views.edit_agent, name='edit_agent'),
    path('delete_agent/<int:id>/', views.delete_agent, name='delete_agent'),




    path('agentdashboard',views.agentdashboard,name='agentdashboard'),
    path('add_client',views.add_client,name='add_client'),
    path('add_clientdb',views.add_clientdb,name='add_clientdb'),
    path('view_client',views.view_client,name='view_client'),
    path('client/<int:client_id>/details/', views.client_moredetails, name='client_moredetails'),
    path('client_back',views.client_back,name='client_back'),
    path('edit/<int:client_id>/', views.edit_client, name='edit_client'),
    path('delete/<int:client_id>/', views.delete_client, name='delete_client'),
    path('logout',views.logout,name='logout'),



    path('add_campaign',views.add_campaign,name='add_campaign'),
    path('add_campaigndb',views.add_campaigndb,name='add_campaigndb'),
    path('view_campaign',views.view_campaign,name='view_campaign'),
    path('campaign/<int:campaign_id>/agent-participate/',views.agent_participate, name='agent_participate'),
    path('agent_back',views.agent_back,name='agent_back'),
    path('campaign/<int:campaign_id>/collected-clients/',views.campaign_collectedclients,name='campaign_collectedclients'),
    path('view_campaigncollectedclients/<int:client_id>/',views.view_campaigncollectedclients,name='view_campaigncollectedclients'),
    path('back_campaign',views.back_campaign,name='back_campaign'),
    path('campaigns/edit/<int:campaign_id>/', views.edit_campaign, name='edit_campaign'),
    path('campaigns/delete/<int:campaign_id>/', views.delete_campaign, name='delete_campaign'),




    path('reset_password',views.reset_password,name='reset_password'),
    path('reset',views.reset,name='reset'),
    path('edit_profile',views.edit_profile,name='edit_profile'),
    path('editprofile_agent/<int:id>/',views.editprofile_agent,name='editprofile_agent'),
    path('view_profile',views.view_profile,name='view_profile'),
    path('back1',views.back1,name='back1'),


    path('campaigns/', views.alloted_campaign, name='alloted_campaign'),
    path('campaign/add-clientlist/<int:campaign_id>/', views.add_clientlist, name='add_clientlist'),
    path('campaign/add_clientlistdb', views.add_clientlistdb, name='add_clientlistdb'),
   

   
]