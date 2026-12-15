function problema_10_87()
  % Problema 10.87 (Alexander y Sadiku, 3.ª ed., sección 10.8): tensiones de nodo con dos fuentes de corriente.
  % Matriz de admitancias de 3 x 3.
  Y12 = 1/(2 - 4i);                           % rama 1-2
  Y13 = 1/(10i);                              % rama 1-3
  A = [1/8 + Y12 + Y13,  -Y12,                -Y13;           % nodo 1
       -Y12,             Y12 + 1/(6i) + 1,    -1;             % nodo 2
       -Y13,             -1,                  Y13 + 1 + 1/(-2i)];   % nodo 3
  x = A \ [4; 0; -2];
  V1 = x(1); V2 = x(2); V3 = x(3);
  printf('V1 = %.6g%+.6gi V\n', partes(V1));
  printf('V2 = %.6g%+.6gi V\n', partes(V2));
  printf('V3 = %.6g%+.6gi V\n', partes(V3));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
