function problema_10_81()
  % Problema 10.81 (Alexander y Sadiku, 3.ª ed., sección 10.8): análisis nodal de un circuito con dos fuentes.
  % Incógnitas [VM; VR; VQ; VS], con VT = VM + 24.
  Y = 1/(-2i);                                % capacitor entre T y R
  A = [Y + 1/10,  -Y,                   -1/10,                    0;           % supernodo T-M
       -Y,        Y + 1/30 + 1/25,      -1/30,                    -1/25;       % nodo R
       -1/10,     -1/30,                1/10 + 1/30 + 1/(4i),     0;           % nodo Q
       0,         -1/25,                0,                        1/25 + 1/40];   % nodo S
  b = [4 - 24*Y; 24*Y; 0; 0];                 % VT = VM + 24 pasa al lado derecho
  x = A \ b;
  Vo = x(4);
  printf('Vo = %.6g%+.6gi V\n', partes(Vo));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
