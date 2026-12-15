START
INPUT quantity
SET total = 35*quantity
OUTPUT total
END

START
INPUT x
IF x > >= < <= == !=
    OUTPUT "YES"
ELSE
    OUTPUT "NO"
END IF
END

START
INPUT quantity
SET totl = 50*quantity
IF quantity >= 3 THEN
    SET disconut = total*0.10
ELST
    SET disconut = 0
END IF
SET net = total - discount
OUTPUT net
END
