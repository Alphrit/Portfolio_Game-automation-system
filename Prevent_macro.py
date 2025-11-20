import pygetwindow as gw
import pyautogui
import random
import time
import pyautogui
import math
import cv2
import numpy as np
import copy
from PIL import Image

def click(hr) :
    pyautogui.moveTo(random.uniform(hr[0], hr[2]), random.uniform(hr[1], hr[3]))
    pyautogui.doubleClick()
    
def calculate_distance(p1, p2):
    return math.sqrt((p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2)

def reorder_macrotree_coords(previous_coords, current_coords):
    reordered_coords = {}
    used_coords = set()

    for previous_key, previous_value in previous_coords.items():
        min_distance = float('inf')
        closest_key = None

        for current_key, current_value in current_coords.items():
            if current_key not in used_coords:
                distance = calculate_distance(previous_value[:2], current_value[:2])
                if distance < min_distance:
                    min_distance = distance
                    closest_key = current_key

        reordered_coords[previous_key] = current_coords[closest_key]
        used_coords.add(closest_key)

    return reordered_coords

window = pyautogui.getActiveWindow()

window_title = 'NoxPlayer'

windows = gw.getWindowsWithTitle(window_title)


if windows:
    window = windows[0]
    image_path = f"C:/Visual_Studio_Code/GrowCastle/file/{1}.png"
    image = cv2.imread(image_path)

    height, width, channels = image.shape
    start_coords = (0, 0)
    end_coords = (0, 0)
    midpoint_color = (127, 165, 189)
    background_color = (73, 87, 98)
    movecount = 0
    lastvector = False

    converted_macrotree_coords = {
            'macrotree1': (width * 0.6468, height * 0.1306), 
            'macrotree2': (width * 0.6468, height * 0.3806), 
            'macrotree3': (width * 0.6468, height * 0.6306), 
            'macrotree4': (width * 0.4931, height * 0.7164), 
            'macrotree5': (width * 0.3440, height * 0.6306), 
            'macrotree6': (width * 0.3440, height * 0.3806), 
            'macrotree7': (width * 0.3440, height * 0.1306), 
            'macrotree8': (width * 0.4931, height * 0.0485)
    }
    macrobar = (((window.width)*0.2635)+window.left, 
                ((window.height)*0.2767)+window.top, 
                ((window.width)*0.7026)+window.left, 
                ((window.height)*0.7465)+window.top)

    macrobarstart = (((window.width)*0.6447)+window.left, 
                ((window.height)*0.7698)+window.top, 
                ((window.width)*0.7403)+window.left, 
                ((window.height)*0.8418)+window.top)

    macrotree_click_coords = {
        'macrotree1': (((window.width)*0.5444) + window.left + ((window.width)*0.01), 
                ((window.height)*0.4112)+window.top), 
        'macrotree2': (((window.width)*0.5644)+window.left + ((window.width)*0.01), 
                ((window.height)*0.5237)+window.top), 
        'macrotree3': (((window.width)*0.5444)+window.left + ((window.width)*0.01), 
                ((window.height)*0.6441)+window.top), 
        'macrotree4': (((window.width)*0.4779)+window.left + ((window.width)*0.01), 
                ((window.height)*0.6810)+window.top), 
        'macrotree5': (((window.width)*0.4106)+window.left + ((window.width)*0.01), 
                ((window.height)*0.6441)+window.top), 
        'macrotree6': (((window.width)*0.3897)+window.left + ((window.width)*0.01), 
                ((window.height)*0.5237)+window.top), 
        'macrotree7': (((window.width)*0.4106)+window.left + ((window.width)*0.01), 
                ((window.height)*0.4112)+window.top), 
        'macrotree8': (((window.width)*0.4779)+window.left + ((window.width)*0.01), 
                ((window.height)*0.3638)+window.top)
    }



    previous_macrotree_midpoint_coords = {
                'macrotree1': (283, 76),
                'macrotree2': (305, 143),
                'macrotree3': (282, 210),
                'macrotree4': (215, 232), 
                'macrotree5': (148, 210),
                'macrotree6': (126, 143), 
                'macrotree7': (149, 76), 
                'macrotree8': (216, 52)
        }

    macrotree_coords = {
            'macrotree1': (0, 0, 0, 0, 0, 0, 0, 0, 0, 0),
            'macrotree2': (0, 0, 0, 0, 0, 0, 0, 0, 0, 0),
            'macrotree3': (0, 0, 0, 0, 0, 0, 0, 0, 0, 0),
            'macrotree4': (0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 
            'macrotree5': (0, 0, 0, 0, 0, 0, 0, 0, 0, 0),
            'macrotree6': (0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 
            'macrotree7': (0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 
            'macrotree8': (0, 0, 0, 0, 0, 0, 0, 0, 0, 0)
    }
    previous_macrotree_coords = {
            'macrotree1': (0, 0, 0, 0, 0, 0, 0, 0, 0, 0),
            'macrotree2': (0, 0, 0, 0, 0, 0, 0, 0, 0, 0),
            'macrotree3': (0, 0, 0, 0, 0, 0, 0, 0, 0, 0),
            'macrotree4': (0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 
            'macrotree5': (0, 0, 0, 0, 0, 0, 0, 0, 0, 0),
            'macrotree6': (0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 
            'macrotree7': (0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 
            'macrotree8': (0, 0, 0, 0, 0, 0, 0, 0, 0, 0)
    }


    num_images = 80

    screenshot = pyautogui.screenshot()
    cropped_image = screenshot.crop((macrobar))
        
    cropped_image.save(f"C:/Visual_Studio_Code/GrowCastle/file/1.png")
        
    click(macrobarstart)

    for i in range(num_images):
        screenshot = pyautogui.screenshot()

        cropped_image = screenshot.crop((macrobar))

        cropped_image.save(f"C:/Visual_Studio_Code/GrowCastle/file/{i + 1}.png")


    for i in range(8, 23):
        image_path = f"C:/Visual_Studio_Code/GrowCastle/file/{i}.png"

        image = cv2.imread(image_path)
        print(converted_macrotree_coords)

        target_color = np.array([(145, 194, 214)])
        diamond_color = np.array([(247, 195, 63)])
        tolerance = 15
        tolerance2 = 100

        lower_bound = target_color - tolerance
        upper_bound = target_color + tolerance

        lower_diamond_bound = diamond_color - tolerance2
        upper_diamond_bound = diamond_color + tolerance2

        mask = cv2.inRange(image, lower_bound, upper_bound)
        diamond_mask = cv2.inRange(image, lower_diamond_bound, upper_diamond_bound)

        image[mask != 0] = [0, 255, 0]
        image[diamond_mask != 0] = [0, 0, 0]

        hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        diamondcontours, _ = cv2.findContours(diamond_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        min_area = 130


        count_black_blobs = 0
        for contour in diamondcontours:
            area = cv2.contourArea(contour)
            if area >= min_area:
                count_black_blobs += 1
                M = cv2.moments(contour)
                if M["m00"] != 0:
                    cX = int(M["m10"] / M["m00"])
                    cY = int(M["m01"] / M["m00"])
                    cv2.circle(image, (cX, cY), 5, (0, 0, 255), -1)
                else:
                    pass

        count = 0
        for contour in contours:
            area = cv2.contourArea(contour)
            if area >= min_area:
                count += 1
        if count < 7:
            break

        count = 0
        for contour in contours:
            area = cv2.contourArea(contour)
            if area >= min_area:
                count += 1
                leftmost = tuple(map(int, contour[contour[:, :, 0].argmin()][0]))
                rightmost = tuple(map(int, contour[contour[:, :, 0].argmax()][0]))
                topmost = tuple(map(int, contour[contour[:, :, 1].argmin()][0]))
                bottommost = tuple(map(int, contour[contour[:, :, 1].argmax()][0]))

                if calculate_distance(topmost, bottommost) > calculate_distance(leftmost, rightmost):
                    leftmost, rightmost = topmost, bottommost

                cv2.circle(image, leftmost, 5, (count * 30, count * 30, 255), -1)
                cv2.circle(image, rightmost, 5, (count * 30, count * 30, 255), -1)
                cv2.line(image, leftmost, rightmost, (count * 30, count * 30, 255), 2)
                midpoint = ((leftmost[0] + rightmost[0]) // 2, (leftmost[1] + rightmost[1]) // 2)
                cv2.circle(image, midpoint, 5, (count * 30, count * 30, 255), -1)


                dx = rightmost[0] - leftmost[0]
                dy = rightmost[1] - leftmost[1]
                angle = math.atan2(dy, dx)
                
                perpendicular_angle = angle + math.pi / 2
                
                offset_x = int(23 * math.cos(perpendicular_angle))
                offset_y = int(23 * math.sin(perpendicular_angle))
                
                new_point = (midpoint[0] + offset_x, midpoint[1] + offset_y)
                new_point2 = (midpoint[0] - offset_x, midpoint[1] - offset_y)
                

                rgb_color1 = image[new_point[1], new_point[0]]
                rgb_color2 = image[new_point2[1], new_point2[0]]

                
                distance1 = np.linalg.norm(midpoint_color - rgb_color1)
                distance2 = np.linalg.norm(midpoint_color - rgb_color2)

                if  np.array_equal(rgb_color1, background_color) or np.array_equal(rgb_color2, background_color):
                    if np.array_equal(rgb_color1, background_color):
                        new_point, new_point2 = new_point2, new_point
                        rgb_color1, rgb_color2 = rgb_color2, rgb_color1
                elif not np.array_equal(rgb_color1, background_color) and not np.array_equal(rgb_color2, background_color):

                    if distance1 > distance2:
                        new_point, new_point2 = new_point2, new_point
                        rgb_color1, rgb_color2 = rgb_color2, rgb_color1

                if np.all(rgb_color1 == rgb_color2):
                    min_distance_new_point = float('inf')
                    min_distance_new_point2 = float('inf')

                    for name, coords in previous_macrotree_midpoint_coords.items():
                        distance_to_new_point = calculate_distance(coords, new_point)
                        distance_to_new_point2 = calculate_distance(coords, new_point2)
                        
                        min_distance_new_point = min(min_distance_new_point, distance_to_new_point)
                        min_distance_new_point2 = min(min_distance_new_point2, distance_to_new_point2)

                    if min_distance_new_point > min_distance_new_point2:
                        new_point, new_point2 = new_point2, new_point
                        rgb_color1, rgb_color2 = rgb_color2, rgb_color1
                
                cv2.circle(image, new_point2, 5, (0, 0, 0), -1)
                cv2.line(image, midpoint, new_point2, (0, 0, 0), 2)

                min_distance = float('inf')
                close_macrotree = None
                
                for macrotree, prev_midpoint in previous_macrotree_midpoint_coords.items():
                    distance = calculate_distance(new_point, prev_midpoint)
                    if distance < min_distance:
                        min_distance = distance
                        close_macrotree = macrotree

                if close_macrotree:
                    macrotree_coords[close_macrotree] = (
                        leftmost[0], leftmost[1], rightmost[0], rightmost[1],
                        midpoint[0], midpoint[1], new_point[0], new_point[1]
                    )



        
        
        if movecount > 0:
            movecount += 1

        previous_macrotree_midpoint_coords = {}
        for key, value in macrotree_coords.items():
            previous_macrotree_midpoint_coords[key] = (value[6], value[7])

        if count_black_blobs >= 1:
            min_distance = float('inf')
            closest_macrotree = None

            for i in range(1, 9):
                macrotree_name = f'macrotree{i}'
                macrotree_point = (macrotree_coords[macrotree_name][6], macrotree_coords[macrotree_name][7])

                distance = calculate_distance((cX, cY), macrotree_point)
                
                if distance < min_distance:
                    min_distance = distance
                    closest_macrotree = macrotree_name

            diamond_macrotree = closest_macrotree
        print(f"다이아몬드 트리는 {diamond_macrotree}")
        if previous_macrotree_coords[diamond_macrotree][6] != 0 and previous_macrotree_coords[diamond_macrotree] != macrotree_coords[diamond_macrotree]:
            cv2.arrowedLine(image, (previous_macrotree_coords[diamond_macrotree][6], previous_macrotree_coords[diamond_macrotree][7]), (macrotree_coords[diamond_macrotree][6], macrotree_coords[diamond_macrotree][7]), (255, 0, 0), 2)
            cv2.circle(image, (previous_macrotree_coords[diamond_macrotree][6], previous_macrotree_coords[diamond_macrotree][7]), 5, (0, 255, 0), -1)
            cv2.circle(image, (macrotree_coords[diamond_macrotree][6], macrotree_coords[diamond_macrotree][7]), 5, (255, 0, 0), -1)
            print(f"시작: {(previous_macrotree_coords[diamond_macrotree][6], previous_macrotree_coords[diamond_macrotree][7])} -> 끝: {(macrotree_coords[diamond_macrotree][6], macrotree_coords[diamond_macrotree][7])}")
            if movecount == 0:
                start_coords = list(previous_macrotree_coords[diamond_macrotree][6:8])
                movecount += 1
            lastvector = True
            
        previous_macrotree_coords = macrotree_coords.copy()
        print(f"movecount: {movecount}")

    correction_value = 0
    if diamond_macrotree == 'macrotree8':
        correction_value = 0        
    elif diamond_macrotree == 'macrotree1' or diamond_macrotree == 'macrotree7':
        correction_value = -1
    elif diamond_macrotree == 'macrotree2' or diamond_macrotree == 'macrotree6':
        correction_value = -18
    elif diamond_macrotree == 'macrotree3' or diamond_macrotree == 'macrotree5':
        correction_value = -10
    elif diamond_macrotree == 'macrotree4':
        correction_value = -10

    end_coords = macrotree_coords[diamond_macrotree][6], macrotree_coords[diamond_macrotree][7]
    end_coords = list(end_coords)

    correction_start_coords = list(start_coords)
    correction_start_coords[1] += correction_value


    correction_end_coords = list(end_coords)
    if not lastvector:
        movecount -= 1

    one_picture_move = calculate_distance(start_coords, end_coords)/movecount
    if correction_start_coords[1] > end_coords[1] and one_picture_move > 2:
        one_picture_move -= 2

    if movecount == 1:
        one_picture_move *= 2
    print(f"한 사진 당 이동한 거리: {one_picture_move}")
    for key, coord in converted_macrotree_coords.items():
        x, y = coord
        cv2.circle(image, (int(x), int(y)), 5, (255, 255, 255), -1)

    if correction_start_coords[1] > end_coords[1]:
        correction_end_coords[1] += 10
        print("위로 이동함")
        



    if start_coords != (0, 0):
        cv2.arrowedLine(image, (correction_start_coords), (end_coords), (255, 255, 255), 2)
        cv2.circle(image, (start_coords), 5, (0, 255, 0), -1)
        cv2.circle(image, (end_coords), 5, (255, 0, 0), -1)
        
        direction_vector = np.array(end_coords) - np.array(correction_start_coords)
        
        unit_vector = direction_vector / np.linalg.norm(direction_vector)
        

        prolongation = 50
        if one_picture_move < 2:
            prolongation = 30
        elif one_picture_move >= 5:
            prolongation = 70
        extended_vector = unit_vector * prolongation
        
        new_end_coords = np.array(end_coords) + extended_vector



        new_end_coords = tuple(new_end_coords.astype(int))
                
        if (new_end_coords[0] - correction_end_coords[0]) != 0:
            slope = (new_end_coords[1] - correction_end_coords[1]) / (new_end_coords[0] - correction_end_coords[0])
        else:
            slope = np.inf

        print("직선의 기울기:", slope)

        curve, curve_x, curve_y = 15, 0, 0
        if (slope < 9 and slope > 2.5) or (slope > -9 and slope < -7):
            if (correction_end_coords[0] + new_end_coords[0]) >= width:
                print("오른쪽")
                curve_x = -curve
            elif (correction_end_coords[0] + new_end_coords[0]) < width:
                print("왼쪽")
                curve_x = curve
            if (correction_end_coords[1] + new_end_coords[1]) >= height:
                print("아래")
                curve_y = -curve
            elif (correction_end_coords[1] + new_end_coords[1]) < height:
                print("위")
                curve_y = curve

        control_point = ((correction_end_coords[0] + new_end_coords[0]) // 2 + curve_x, (correction_end_coords[1] + new_end_coords[1]) // 2 + curve_y)

        direction_vector2 = np.array(new_end_coords) - np.array(control_point)
        
        unit_vector2 = direction_vector2 / np.linalg.norm(direction_vector2)
        
        extended_vector2 = unit_vector2 * 100
        new_end_coords2 = np.array(new_end_coords) + extended_vector2


        new_end_coords2 = tuple(new_end_coords2.astype(int))
                
        curve_points = np.array([correction_end_coords, control_point, new_end_coords, new_end_coords2])

        cv2.polylines(image, [curve_points], isClosed=False, color=(255, 0, 255), thickness=2)

        diamond_macrotree_coords = converted_macrotree_coords[diamond_macrotree]

        distances = []

        for macrotree, coords in converted_macrotree_coords.items():
            if macrotree != diamond_macrotree:
                distance = calculate_distance(diamond_macrotree_coords, coords)
                distances.append((macrotree, distance))

        distances.sort(key=lambda x: x[1])

        first_place_macrotree = distances[0][0]
        second_place_macrotree = distances[1][0]
        third_place_macrotree = distances[2][0]
        fourth_place_macrotree = distances[3][0]
        fifth_place_macrotree = distances[4][0]
        sixth_place_macrotree = distances[5][0]
        seventh_place_macrotree = distances[6][0]

        if diamond_macrotree != 'macrotree4' and correction_start_coords[1] <= end_coords[1] and diamond_macrotree:
            a = 0
            if correction_start_coords[1] > end_coords[1] and diamond_macrotree != 'macrotree2' and diamond_macrotree != 'macrotree6':
                a = 1.85
            elif correction_start_coords[1] < end_coords[1]:
                a = 3
            elif diamond_macrotree == 'macrotree2' or diamond_macrotree == 'macrotree6':
                a = 5.2
            if one_picture_move > a:
                del converted_macrotree_coords[first_place_macrotree]
                del converted_macrotree_coords[second_place_macrotree]
            elif one_picture_move < a:
                del converted_macrotree_coords[third_place_macrotree]
                del converted_macrotree_coords[fourth_place_macrotree]
                del converted_macrotree_coords[fifth_place_macrotree]
                del converted_macrotree_coords[sixth_place_macrotree]
                del converted_macrotree_coords[seventh_place_macrotree]

        print(f"{start_coords} -> {end_coords}")

        delpoint = 0
        if correction_start_coords[1] > end_coords[1]:
            if diamond_macrotree != 'macrotree6' and diamond_macrotree != 'macrotree2':
                delpoint = 100
            else:
                delpoint = 10
        elif correction_start_coords[1] < end_coords[1]:
            delpoint = -10

        if diamond_macrotree != 'macrotree4' and diamond_macrotree != 'macrotree8':
            for macrotree in list(converted_macrotree_coords.keys()):
                if correction_start_coords[1] > end_coords[1]:
                    if converted_macrotree_coords[macrotree][1] > diamond_macrotree_coords[1] + delpoint:
                        del converted_macrotree_coords[macrotree]
                        print(f"{macrotree} 삭제됨")
                elif correction_start_coords[1] < end_coords[1]:
                    if converted_macrotree_coords[macrotree][1] < diamond_macrotree_coords[1] + delpoint:
                        del converted_macrotree_coords[macrotree]
                        print(f"{macrotree} 삭제됨")
        if diamond_macrotree == 'macrotree4' or diamond_macrotree == 'macrotree8':
            if slope != np.inf and (slope <= 8 and slope >= -8):
                print("양극단 삭제")
                del converted_macrotree_coords['macrotree4']
                del converted_macrotree_coords['macrotree8']

        if diamond_macrotree in converted_macrotree_coords:
            del converted_macrotree_coords[diamond_macrotree]

        print("남은 macrotree:", converted_macrotree_coords) 


        min_distance = float('inf')
        result_macrotree = None

        for tree_name, tree_coords in converted_macrotree_coords.items():
            distance = cv2.pointPolygonTest(curve_points, tree_coords, True)
            abs_distance = abs(distance)
            print(tree_name, abs_distance)
            if abs_distance < min_distance:
                min_distance = abs_distance
                result_macrotree = tree_name

        print(f"결과 macrotree: {result_macrotree}")

        if result_macrotree in macrotree_coords:
            coords = macrotree_click_coords[result_macrotree]
            pyautogui.moveTo(coords[0], coords[1])
            pyautogui.doubleClick()
            time.sleep(0.01)
            pyautogui.doubleClick()
        else:
            print("오류: 잘못된 macrotree 이름입니다.")