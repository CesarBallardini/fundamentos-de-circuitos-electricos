function problema_de_practica_6_14()
  % Problema de práctica 6.14 (Alexander y Sadiku, 3.ª ed., sección 6.6, p. 236): diferenciador con entrada en rampa.
  % R = 10 kΩ, C = 2 µF, vi = 3t V: vo = -RC dvi/dt.
  % Respuesta del libro: -60 mV.
  R = 10e3; C = 2e-6; pendiente = 3;  % Ω, F, V/s
  printf('RC = %.6g ms\n', R * C * 1e3);
  printf('iC = %.6g µA\n', C * pendiente * 1e6);
  printf('vo = %.6g mV\n', -R * C * pendiente * 1e3);
end
