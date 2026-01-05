# КОД ДЛЯ УДАЛЕНИЯ ФОНА ИЗОБРАЖЕНИЙ 

from rembg import remove
import os



def background_removal (input_path, output_dir):

    # Создаем имя для выходного файла
    input_filename = os.path.basename(input_path)  # 'photo_1.jpg'
    name_without_ext = os.path.splitext(input_filename)[0]  # 'photo_1'
    output_filename = f"{name_without_ext}.jpg"  
    output_path = os.path.join(output_dir, output_filename)  # Полный путь к файлу




    # Читаем исходное изображение
    with open(input_path, 'rb') as input_file:
        input_data = input_file.read()
    
    # Удаляем фон
    output_data = remove(input_data)
    
    # Сохраняем результат
    with open(output_path, 'wb') as output_file:
        output_file.write(output_data)


input_path = r'D:\Git\data_segmentation_git\train'
output_dir = r'D:\Git\data_segmentation_git\res_train'

categorys = ["abraham_grampa_simpson", "bart_simpson", "homer_simpson", "lisa_simpson", "marge_simpson", "milhouse_van_houten", "ned_flanders", "principal_skinner"]

# for category in categorys:
#     var_1 = fr'{input_path}\{category}' 
#     for i in os.listdir(var_1):
#         var_2 = fr'{output_dir}\{category}'
#         background_removal(var_1+'\\'+i, var_2)

