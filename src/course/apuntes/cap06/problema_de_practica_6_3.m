function problema_de_practica_6_3()
  % Problema de práctica 6.3 (Alexander y Sadiku, 3.ª ed., sección 6.2, p. 221): tensión a partir de la corriente.
  % i = 50 sen 120 pi t mA en 100 µF, v(0) = 0: v = Im/(w C) (1 - cos w t).
  % Respuesta del libro: 93.14 mV en 1 ms y 1.736 V en 5 ms.
  C = 100e-6;                    % F
  Im = 50e-3; omega = 120 * pi;  % A, rad/s
  k = Im / (omega * C);          % V, amplitud de la parte variable
  v = @(t) k * (1 - cos(omega * t));
  printf('k = %.6g V\n', k);
  printf('v(1 ms) = %.6g mV\n', v(1e-3) * 1e3);
  printf('v(5 ms) = %.6g V\n', v(5e-3));
end
