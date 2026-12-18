function problema_5_2()
  % Problema 5.2 (Alexander y Sadiku, 3.ª ed., sección 5.2): salida en lazo abierto.
  % Lazo abierto: vo = A (v2 - v1), con v2 la entrada no inversora.
  A = 1e5; v1 = 10e-6; v2 = 20e-6;   % v1: entrada inversora; v2: no inversora
  printf('vo = %.6g V\n', A * (v2 - v1));
end
