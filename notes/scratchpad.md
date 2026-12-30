## Scratchpad

### To add/explore
Pendulum physics (with gravity)
Control each arm by choosing with W and S keys, changing respective line colour (something with lists?)
Smarter way of defining each arm (loops? functions)
Obviously inverse kinematics
Click to set target, show distance from endpoint to target. Figure should set to zero
Add joints (circles) and each hinge/anchor


### Down the line
Look at 3d control

### extra tips/questions from AI
Make joint 2 relative to link 1. Right now both angles are measured from horizontal, so turning arm 1 carries arm 2 along without rotating it. A motor at an elbow doesn't behave like that, and IK gets built on this.
Fix your time units. clock.tick(60) / 100 isn't seconds, so everything runs 10x faster than your numbers say: 300°/s and 600°/s.
Add the third link. Your finish line is a 3-joint arm. Make it work for any number of links now, not by copying a block.
Report the endpoint in arm coordinates: origin at the base, y pointing up, rounded to 1 decimal. You'll compare targets against this.
Move the arm maths out of the drawing loop into its own function: angles in, joint positions out. Your 100-target test needs to run it without a window.
