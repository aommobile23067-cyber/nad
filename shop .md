--2.1
START
INPUT N
SET total = N * 300
OUTPUT total
END
--2.2
START
INPUT N
SET total = 0
SET i = 1

WHILE i <= N DO
    INPUT price
    SET total = total + price
    SET i = i + 1
END WHILE

OUTPUT total
END
--3
START
INPUT price
INPUT quantity
SET total = price * quantity

IF quantity > 5 THEN
    SET discount = total * 0.10
    SET net = total discount -
ELSE
    SET nrt = total
END IF

OUTPUT net
END