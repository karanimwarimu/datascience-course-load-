def clean_names(names) :
    return list(map(lambda x : x.strip().title( ) , names))

names_list =["Josn              KILLA" , "INA Ansie " , "  MAry TRESssdwW"]

print(clean_names(names_list))