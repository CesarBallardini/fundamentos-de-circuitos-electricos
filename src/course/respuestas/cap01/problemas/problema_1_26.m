function problema_1_26()
  % Problema 1.26 (Alexander y Sadiku, 3.ª ed., sección 1.7): corriente, potencia y energía de una batería.
  % I = capacidad/t; P = V I; W = P t.
  I = 0.8 / 10;   % A
  P = 6 * I;      % W
  printf('a) I = %.6g A\n', I);
  printf('b) P = %.6g W\n', P);
  printf('c) W = %.6g kWh\n', P * 10 / 1000);
end
