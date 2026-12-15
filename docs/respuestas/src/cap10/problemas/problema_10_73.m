function problema_10_73()
  % Problema 10.73 (Alexander y Sadiku, 3.ª ed., sección 10.7): impedancia de entrada de un filtro de Sallen-Key.
  % Incógnitas [VM; Vo] con Vs = 1 V; Zen = Vs/Is en kΩ.
  w = 5000;                                   % rad/s
  R1 = 10e3; R2 = 20e3; C1 = 10e-9; C2 = 20e-9;
  A = [1/R2,                     -(1/R2 + 1i*w*C2);   % nodo P (VP = Vo)
       1/R1 + 1/R2 + 1i*w*C1,    -(1/R2 + 1i*w*C1)];  % nodo M
  x = A \ [0; 1/R1];                          % con Vs = 1 V
  Is = (1 - x(1)) / R1;
  Zen_k = 1 / Is / 1e3;
  printf('Zen = %.6g%+.6gi kΩ\n', partes(Zen_k));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
