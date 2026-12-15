function problema_4_24()
  % Problema 4.24 (Alexander y Sadiku, 3.ª ed., sección 4.4): transformaciones con una fuente controlada por Vx.
  % 40 V con 8 ohm -> 5 A; 3 A con 10 ohm -> 30 V en serie; LCK en b y c con Vx = 40 - vb.
  A = [1/8 + 1/10, -1/10;           % LCK en b
       -1/10 + 2,   1/10 + 1/10];   % LCK en c, con Vx = 40 - vb
  x = A \ [40/8 - 30/10; 30/10 + 80];
  printf('Vx = %.6g V\n', 40 - x(1));
  printf('v 10 Ω vertical = %.6g V\n', x(2));
end
