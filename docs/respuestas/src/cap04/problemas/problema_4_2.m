function problema_4_2()
  % Problema 4.2 (Alexander y Sadiku, 3.ª ed., sección 4.2): escalera alimentada con 1 A y con 1 µA.
  % Con 1 A, divisores de corriente en a y en b; con 1 uA, por linealidad, un millón de veces menos.
  r_c = 4 + 2;                          % rama de la salida
  r_b = 6 * r_c / (6 + r_c);            % desde b hacia la derecha
  i_ab = 1 * 8 / (8 + 5 + r_b);         % divisor de corriente en a, con 1 A
  i_c = i_ab * 6 / (6 + r_c);           % divisor de corriente en b
  vo = 2 * i_c;                         % con 1 A, en V
  vo_micro = vo * 1e-6;                 % con 1 uA, en V (linealidad)
  printf('vo con 1 A = %.6g V\n', vo);
  printf('vo con 1 µA = %.6g µV\n', vo_micro / 1e-6);
end
