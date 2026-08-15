====================================================            
THE HAPPY ICON COLLECTION FOR WINDOWS 95 v4 APRIL 97

          MICROANGELO LIBRARIAN EDITION
                                                               
      http://dspace.dial.pipex.com/watts/andy/                      
====================================================        

CONTENTS
========

1. Welcome
2. New in this version
3. Usage with shortcuts
4. Mac -> PC icons
5. 256 Colour icons
6. Icons for BMP files
7. Fixing Explorer icons
8. Converting ICO files to GIF/BMP files
9. The Author
10. Credits

WELCOME
=======
HI there, fellow icon collectors! Here is a cool collection of icons 
which I have collected from various sources including:

* The ICOholic Collection 2
* Converted by me from Macintosh (some toons originally by Dave Schutz)
* The Simpsons Icon Collection vol. 4 (found on ftp.winsite.com)
* Some from the 3000 icon collection which I cleaned up
* The 'World Flags' Collection
* Loads of 256c icons by Tony Clemens
* EMAILed to me from many people (too many to list here) Thanks!
* Converted from bitmaps (GIFs, JPGs etc.)
* Some I drew from scratch
* A few pinched from other places on the 'net

Only the best hand picked icons end up in this collection!

These icons are most useful to Windows 95 users who can use them for 
their shortcut folders and DOS games.  Use the them on your desktop 
to make it more fun! 

The 256 colour versions will only show up in certain video modes:

Video Mode	Icon
Colours		Colours

16		16
256		16
High Colour	256
True Colour	256

To use 256 colour icons, double click on Icon Colour Level.  This
used to be part of Microangelo - now it is integrated into Microangelo
Engineer.  Download the latest Microangelo from www.impactsoft.com!

Some icons will also be 48x48 as well as the usual 32x32 for extra detail!

2. NEW IN THIS VERSION
======================

The icons are now in ICL Microangelo Librarian format so they will no longer
take a silly amount of hard disk space.  I also removed the animated cursors 
for size reasons.

3. USAGE WITH SHORTCUTS (Or Aliases? :) IN WIN95
================================================
1. Right click a shortcut icon you wish to change
2. Click Properties
3. Click Change Icon . . .
4. Click Browse
5. Change the Files of type to All Files
5. Find the icon library you wish to use from the path C:\WINDOWS\ICONS
6. Select the icon you want and Click OK

You can't currently change the icons for actual folders like on the Mac,
if any programmers are reading this take note!

4. MAC -> PC ICONS
==================
To convert the Mac icons to the PC I did the following:

1. I took a screen shot of the Mac desktop and saved it in PICT format.
2. Renamed the files with PCT file extension.
3. Copied the files to a PC disk and loaded them into Corel Photo Paint
   (I would have used PSP but it did not support PICT :(
4. Cropped the icons and saved them as BMP files
5. Imported the BMP files into Microangelo
6. Saved them to disk (obviously!)

5. 256 COLOUR ICONS
===================
I now have a program, Icon Colour Level, that will edit the following
registry entries automatically.  Double click it and check Show icons
using all possible colours to use 256 colour icons!

You can also give yourself 256 colour icons without any external 
program by modifying the following registry entries:

HKEY_LOCAL_MACHINE\Config\0001\Display\Settings

Look for a BitsPerPixel string. Then under:

HKEY_USERS\.Default\Control Panel\Desktop\WindowMetrics

add a string value:

Shell Icon BPP

and give it a value corresponding to the previous (16 or 24)

NOTE: If there is no WindowMetrics key just add it; the single entry 
for Shell Icon BPP will work.

6. ICONS FOR BMP FILES
======================
To make BMP files have icons that are thumbnails of the bitmaps
themselves, double click on:

Icons for BMP files.reg

or modify the following registry entry:

HKEY_CLASSES_ROOT\Paint.Picture\DefaultIcon\

change the value of (Default) to %1

7. FIXING EXPLORER ICONS
========================
If you ever find that your icons don't show as they should in Explorer,
try double clicking on:

Fix Explorer Icons.reg

This will restore the icon related entries in the system registry.

8. CONVERTING ICO FILES TO GIF/BMP FILES
========================================
1.  Get the icons that you want on screen
2.  Press PRINT SCREEN
3.  Load Paint Shop Pro (http://www.jasc.com)
4.  Select Edit, then Paste
5.  Drag a box around the icon you want
6.  Select Image, then Crop
7.  Select File, then Save As and voila!

Here's a better method :-

1.  Load the icon into Micronagelo Studio
2.  Select the icon by dragging a box around it
3.  Select Edit, then Copy
4.  Load Paint Shop Pro (http://www.jasc.com)
5.  Select Edit, then Paste
6.  Select File, then Save As and bobs your uncle!

9. THE AUTHOR
=============
I don't 'spose you care who I am do you?  I wouldn't care if I was reading
this! I cant take all the credit because I only drew a few of them, but
I wouldn't mind credit for putting this collection together!  All I ask 
is that if you have some good icons, mail them to me and i'll add them to 
the collection!  Also if you have ANYTHING else you think I might like such
as sci-fi, toon and sonic pix, anything to do with games, get uuencoding & 
attaching those files!

Keeper of the collection,
Andy Watts.

+-----------------------------+                                +-------+
|                             |                                | o   o |
| EMAIL: sonic@dial.pipex.com |                                |       |
|                             |                                | \___/ |
+-----------------------------+                                +-------+

Feel free to distribute this collection but please don't distribute the
icons individually! Keep this ZIP file together with this readme file!

This icon collection is FREEWARE!  Spread it to all your friends!

Please feel free to include this on any magazine disk or shareware CD, 
but please send me an email and let me know!

I am still looking icons to add to future versions of the collection,
EMAIL me!  

If you see any cool MAC icons which are not in my collection, send me a
screen shot in any format!

Some icons have their own readme files so read them as well!

10. Credits
===========

ICOHolic Collection:

	Johan Spee
     	Irisstraat 33
     	6666 BE Heteren
     	the Netherlands

Simpsons Icon Collection:

	Jeanette Foshee (original mac icons)
        1603-13th St.
        Boone, IA  50036
	Jfoshee1@aol.com
	
	Tim Anstine (converter to win 3.1)
	tim@unr.edu 
	http://unr.edu/homepage/tim

        256 colour versions converted from mac by Tony Clemens

	The Simpsons is copywrite (c) 20th centuary fox.

Dave Schutz (Mac Icons - mostly toons)

	Alikchi Graphics
	P.O. Box 8132
	Madison, 
	WI  53708
	daschutz@students.wisc.edu

World Flags:

	Jonathan Broadus
	jbroadus@cybernetics.net

JC's Cursors (about 40% of the animated cursors)

	Juan C. Pradas-Bergnes
	12223 N. Armenia Gables Circ.
	Tampa, Florida  33612
	email: huracan@ix.netcom.com
	
Craig Sherman (some cool 256 colour icons) 

	craigs@iadfw.net

Mikael Grande (Some cool 256c DOOM icons & animated cursors)

	grande@algonet.se

Command & Conquer Icons

	Download the complete theme from http://www.westwood.com

X Files Icons
	 
        Most by Brandon Smith (silverchair@value.net)

Eye 'cons

	Wolf
	ccook@faith.gordonc.edu
	http://members.tripod.com/~CyboWolf

The Simpsons, Copland, Floppy Disks, Ninja Turtles, Street Fighter,
Wild Folders & Xmas + others (sorry about pinching your icons - but
theyre so cool!)

        Tony Clemens
	tclemens@ais.net
	http://www.cl.ais.net/tclemens

Bigmaus, Bowling, Washing Machine, Cheque Book & Air Plane .ani's

	Ryan Thomas Ross
	rtrss@mailserv.mta.ca
	http://cs1.mta.ca/~rtrss/

Super Mario RPG + Some Signs & Logos

	Borin Lonh
	L_TUN@wow.com

Sonic 'Toon' Icons

	Jeff Leadbeater
	jeff.leadbeater@mustang.com

Sonic the Hedgehog Icons & Cursors

	Most created by ME!
	Andy Watts
	sonic@dial.pipex.com

	Sonic the Hedgehog is copywrite (c) Sega.

Monty Python Icons

	By Ted (doesn't have an internet account)
	Contact him through
	David Yates, Maldon, UK
	dg-yates@dircon.co.uk

Select Animated Cursors
	
	Juan C. Pradas-Bergnes
	huracan@ix.netcom.com
	http://www.geocities.com/~huracan
	6205 Yorkshire Ct #242
	Tampa, Florida  33614 

All other icons are created by me unless otherwise specified!


See ya, and remember:
Welcome to the world of M$%"$tosh er... Windows 95!


Have fun!
--
        ___------__     .o00o.  .o00o.  .o00o.  .o00o.  .o00o.  .o00o.
 |\__-- /\       _ -    O                                            O
 |/    __       _       O                  Andy Watts                O
 //\  /  \     /__      O             sonic@dial.pipex.com           O
 |  o|  0|__      --_   O                                            O
 \\____-/ __ \   ___ -  O  http://dspace.dial.pipex.com/watts/andy/  O
 (@@   ___/  / /_       O                                            O
    -_____---   --_     O  IRC nick: Sonic_H "Sonic the Hedgehog"    O
    //  \ \\       -    O                                            O
  //|\__/  \\   ___ -   O StH JJ1 WkS+++ AdS++ Arc+++ Flt++ Sega+++  O
  \_\\_____/  \-\       O    Son++++ Knu++ Tal++ Amy+++ Sal+ Bun+    O
      // \\--\|         O    P++ Dwo $++++ E17 Ee27 A18 GM CoUK      O
 ____//  ||_            O                                            O
/___//_\ /___\          .o00o.  .o00o.  .o00o.  .o00o.  .o00o.  .o00o.


Sorey ubout da spellin mistaks!

Still reading? Go back to sleep!
