import numpy as np
import imageio.v3 as imageio
import matplotlib.pyplot as plt

#######################################################################
# Part 1 - numpy
def get_weight_loss_in_k_months(training_data, k):
    return training_data[:, k:] - training_data[:, :-k]

def get_biggest_weight_loss_participant(training_data, participant_names):
    return participant_names[np.argmax(training_data[:, 0] - training_data[:, -1])]

def get_biggest_change_month(training_data, study_months):
    diffs = training_data[:, 1:] - training_data[:, :-1]
    total_change_per_month = np.sum(diffs, axis=0)
    min_index = np.argmin(total_change_per_month)
    return study_months[min_index]

def get_inconsistent_participants(training_data, participant_names):
    diffs = training_data[:, 1:] - training_data[:, :-1]
    inconsistent_mask = np.any(diffs >= 0, axis=1)
    names_array = np.array(participant_names)
    bad_participants = names_array[inconsistent_mask]    
    return list(bad_participants)

def get_biggest_weight_loss_pair(training_data, participant_names, study_months):
    diffs = training_data[:, 1:] - training_data[:, :-1]
    flat_index = np.argmin(diffs)
    num_cols = diffs.shape[1]
    row_index = flat_index // num_cols
    col_index = flat_index % num_cols
    return (participant_names[row_index], study_months[col_index])


#######################################################################
# Part 2 - numpy image processing
def read_image(img_path):
    return np.uint8(imageio.imread(img_path))

def turn_image(image, direction):
    if direction == 'right':
        return image.T[:, ::-1]
    elif direction == 'left':
        return image.T[::-1, :]
    elif direction == 'upside down':
        return image[::-1, ::-1]

def apply_horizontal_fade(image):
    width = image.shape[1]
    fade_vector = np.linspace(1, 0, width)
    faded_image = image * fade_vector
    return np.uint8(faded_image)

def k_segmentation(image, k):
    total_pixels = image.shape[0] * image.shape[1]
    flat_image = np.reshape(image, total_pixels)
    sorted_pixels = np.sort(flat_image)
    colors = (np.arange(k) * 255) // (k - 1)
    new_image = np.zeros(image.shape)
    for i in range(1, k):
        threshold_index = (i * total_pixels) // k - 1
        threshold_value = sorted_pixels[threshold_index]
        color_step = colors[i] - colors[i - 1]
        new_image = new_image + (image > threshold_value) * color_step
    return np.uint8(new_image)

def non_zero_mean(values):
    non_zeros = values[values != 0]
    if non_zeros.shape[0] == 0:
        return 0
    return non_zeros.mean()

def apply_to_patches(image, k, operator=np.mean):
    out_image = np.zeros(image.shape)
    rows = image.shape[0]
    cols = image.shape[1]
    for i in range(0, rows, k):
        for j in range(0, cols, k):
            patch = image[i : i+k, j : j+k]
            patch_value = operator(patch)
            out_image[i : i+k, j : j+k] = patch_value
    return np.uint8(out_image)

def get_second_greatest(values):
    unique_vals = np.unique(values)
    if unique_vals.shape[0] == 1:
        return unique_vals[0]
    return unique_vals[-2]


if __name__ == '__main__':
    def array_compare(a, b, threshold=1e-10):
        return a.shape == b.shape and np.abs(a - b).mean() < threshold

    # Q1 checks
    print('Starting Q1 checks')
    train_data = np.loadtxt('training_data.csv', delimiter=',')
    names = ['Jane', 'Naomi', 'John', 'Moshe']
    study_months_lst = ['November', 'December', 'January', 'February', 'March', 'April']

    diff_data_expected = np.array([[-1.2, -1.2, -5.4, -4.9],
                                   [-4.6, -0.9, -2.2, -2.9],
                                   [-2.2, -0.6,  0.3, -1.9],
                                   [-6.6, -7.2, -5.8, -5.5]])

    print(array_compare(get_weight_loss_in_k_months(train_data, k=2), diff_data_expected))
    print(get_biggest_weight_loss_participant(train_data, names) == 'Moshe')
    print(get_biggest_change_month(train_data, study_months_lst) == 'November')
    print(set(get_inconsistent_participants(train_data, names)) == set(['Jane', 'John']))
    print(get_biggest_weight_loss_pair(train_data, names, study_months_lst) == ('Naomi', 'November'))

    train_data = np.array([[92.3, 91.5, 89.4, 89.2, 88.6, 85.9],
                           [104.6, 102.1, 100.8, 98.5, 96.3, 94.4],
                           [73.2, 72.0, 72.6, 71.4, 71.2, 70.9],
                           [78.3, 78.0, 77.2, 75.8, 74.7, 74.4]])

    diff_data_expected = np.array([[-0.8, -2.1, -0.2, -0.6, -2.7],
                                   [-2.5, -1.3, -2.3, -2.2, -1.9],
                                   [-1.2,  0.6, -1.2, -0.2, -0.3],
                                   [-0.3, -0.8, -1.4, -1.1, -0.3]])
    
    print(array_compare(get_weight_loss_in_k_months(train_data, k=1), diff_data_expected))
    print(get_biggest_weight_loss_participant(train_data, names) == 'Naomi')
    print(get_biggest_change_month(train_data, study_months_lst) == 'March')
    print(get_inconsistent_participants(train_data, names) == ['John'])
    print(get_biggest_weight_loss_pair(train_data, names, study_months_lst) == ('Jane', 'March'))

    # Q2 checks
    print('Starting Q2 checks')
    plot_flag = False # Convert to True to show plots

    # Q2.1
    print('Starting Q2.1 checks')
    img1 = read_image('dog.png')
    img2 = read_image('sloth.png')

    print(len(img1.shape) == len(img2.shape) == 2)
    print(img1.dtype == np.uint8)

    def display_images_side_by_side(image1, image2, title1='Image 1', title2='Image 2'):
        _, axes = plt.subplots(1, 2, figsize=(9, 3))
        axes[0].imshow(image1, cmap='gray')
        axes[0].axis('off')
        axes[0].title.set_text(title1)
        axes[1].imshow(image2, cmap='gray')
        axes[1].axis('off')
        axes[1].title.set_text(title2)
        plt.show()
    if plot_flag:
        display_images_side_by_side(img1, img2, title1='Original Image 1', title2='Original Image 2')

    # Q2.2
    print('Starting Q2.2 checks')
    im1 = np.arange(3*4).reshape((3, 4))

    # Q2.2.a
    im1_right = np.array([
        [8, 4, 0],
        [9, 5, 1],
        [10, 6, 2],
        [11, 7, 3],
    ])
    print(np.all(turn_image(im1, 'right') == im1_right))
    im1_left = np.array([
        [3, 7, 11],
        [2, 6, 10],
        [1, 5, 9],
        [0, 4, 8],
    ])
    print(np.all(turn_image(im1, 'left') == im1_left))

    def display_image_flip(image):
        def turn_image_upside_down(im):
            return turn_image(turn_image(im, 'right'), 'right')

        plt.subplot(2, 2, 1)
        plt.imshow(image, cmap='gray')
        plt.title('original')
        plt.subplot(2, 2, 2)
        plt.imshow(turn_image(image, 'right'), cmap='gray')
        plt.title('right turn')
        plt.subplot(2, 2, 3)
        plt.imshow(turn_image(image, 'left'), cmap='gray')
        plt.title('left turn')
        plt.subplot(2, 2, 4)
        plt.imshow(turn_image_upside_down(image), cmap='gray')
        plt.title('upside down')
        plt.tight_layout()
        plt.show()
    if plot_flag:
        display_image_flip(img2)

    # Q2.3
    print('Starting Q2.3 checks')
    im2 = np.ones((4, 6), dtype=np.uint8) * 255
    im2_gradient = np.array([
        [255, 204, 153, 102, 51, 0],
        [255, 204, 153, 102, 51, 0],
        [255, 204, 153, 102, 51, 0],
        [255, 204, 153, 102, 51, 0]], dtype=np.uint8)
    print(array_compare(im2_gradient, apply_horizontal_fade(im2), threshold=1))
    print(apply_horizontal_fade(im2).dtype == np.uint8)
    if plot_flag:
        display_images_side_by_side(img2, apply_horizontal_fade(img2), title1='Original Image', title2='Faded Image')

    # Q2.4
    print('Starting Q2.4 checks')
    im3 = np.array([[0, 23, 46, 69, 92, 115, 139, 162, 185, 208, 231, 255],
                    [0, 23, 46, 69, 92, 115, 139, 162, 185, 208, 231, 255],
                    [0, 23, 46, 69, 92, 115, 139, 162, 185, 208, 231, 255],
                    [0, 23, 46, 69, 92, 115, 139, 162, 185, 208, 231, 255],
                    [0, 23, 46, 69, 92, 115, 139, 162, 185, 208, 231, 255]],
                   dtype=np.uint8)
    im3_2_segments = np.array([[0, 0, 0, 0, 0, 0, 255, 255, 255, 255, 255, 255],
                               [0, 0, 0, 0, 0, 0, 255, 255, 255, 255, 255, 255],
                               [0, 0, 0, 0, 0, 0, 255, 255, 255, 255, 255, 255],
                               [0, 0, 0, 0, 0, 0, 255, 255, 255, 255, 255, 255],
                               [0, 0, 0, 0, 0, 0, 255, 255, 255, 255, 255, 255]],
                              dtype=np.uint8)
    im3_5_segments = np.array([[0, 0, 0, 63, 63, 127, 127, 127, 191, 191, 255, 255],
                               [0, 0, 0, 63, 63, 127, 127, 127, 191, 191, 255, 255],
                               [0, 0, 0, 63, 63, 127, 127, 127, 191, 191, 255, 255],
                               [0, 0, 0, 63, 63, 127, 127, 127, 191, 191, 255, 255],
                               [0, 0, 0, 63, 63, 127, 127, 127, 191, 191, 255, 255]],
                              dtype=np.uint8)
    print(array_compare(k_segmentation(im3, k=2), im3_2_segments))
    print(array_compare(k_segmentation(im3, k=5), im3_5_segments))

    if plot_flag:
        display_images_side_by_side(im3, k_segmentation(im3, 5), 'Original image', 'k=5 segmentation')

    # Q2.5
    print('Starting Q2.5 checks')
    # Q2.5.a
    values1 = np.array([1, 0, 1])
    print(non_zero_mean(values1) == 1)
    values2 = np.zeros(3)
    print(non_zero_mean(values2) == 0)

    # Q2.5.b
    im = np.array([
    [  0,  96,  38, 216,   0],
    [234,   0,  76,   0,  56],
    [  0,   0,  23,  45,  13],
    [  0,  10,  98,  46, 255],
    [ 12,   0, 134, 134, 111]])
    out = np.array([
        [165., 165., 110., 110.,  56.],
        [165., 165., 110., 110.,  56.],
        [ 10.,  10.,  53.,  53., 134.],
        [ 10.,  10.,  53.,  53., 134.],
        [ 12.,  12., 134., 134., 111.]])
    print(np.all(apply_to_patches(im, k=2, operator=non_zero_mean) == out))

    # Q2.5.c
    print(get_second_greatest(np.array([100, 50, 5, 3, 20])) == 50)
    print(get_second_greatest(np.array([100, 50, 100, 2])) == 50)
    print(get_second_greatest(np.array([10, 10, 10])) == 10)
    print(get_second_greatest(np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])) == 8)

    # if plot_flag:
    #     fig, axes = plt.subplots(2, 2, figsize=(10, 7))
    #     axes[0, 0].imshow(img1, cmap='gray')
    #     axes[0, 1].imshow(apply_to_patches(img1, 10, non_zero_mean), cmap='gray')
    #     axes[1, 0].imshow(img1, cmap='gray')
    #     axes[1, 1].imshow(apply_to_patches(img1, 10, get_second_greatest), cmap='gray')
    #     plt.show()
