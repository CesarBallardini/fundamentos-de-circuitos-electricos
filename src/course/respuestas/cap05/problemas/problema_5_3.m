function problema_5_3()
  % Problema 5.3 (Alexander y Sadiku, 3.ª ed., sección 5.2): salida en lazo abierto con entradas de distinto signo.
  % Lazo abierto: vo = A (v2 - v1) = 2e5 * 50 µV.
  A = 2e5; v1 = -20e-6; v2 = 30e-6;   % v1: entrada inversora; v2: no inversora
  printf('vo = %.6g V\n', A * (v2 - v1));
end
