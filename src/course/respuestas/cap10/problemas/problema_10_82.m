function problema_10_82()
  % Problema 10.82 (Alexander y Sadiku, 3.ª ed., sección 10.8): el circuito del problema 10.19 con el simulador.
  % Incógnitas [VL; VM; VR], con Vo = VL.
  A = [1/(2i) + 1/2,   1/4 + 1/(-4i),  -1/(2i) - 1/4;   % supernodo L-M
       -1/(2i) - 0.2,  -1/4,           1/(2i) + 1/4;    % nodo R (entra 0.2 VL)
       1,              -1,             0];              % VL - VM = 12
  x = A \ [0; 0; 12];
  Vo = x(1);
  printf('Vo = %.6g%+.6gj V\n', partes(Vo));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
