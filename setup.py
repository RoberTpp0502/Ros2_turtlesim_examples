from setuptools import find_packages, setup

package_name = 'turtle_example'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='tpp',
    maintainer_email='tpp@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'draw_a_circle= turtle_example.draw_a_circle:main',
            'predefined_move_never_touch_the_limits= turtle_example.predefined_move_never_touch_the_limits:main',
            'move_by_keybinds= turtle_example.move_by_keybinds:main',
          
        ],
    },
)
