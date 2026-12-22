function problema_de_practica_6_13()
  % Problema de práctica 6.13 (Alexander y Sadiku, 3.ª ed., sección 6.6, p. 235): integrador con entrada constante.
  % R = 25 kΩ, C = 10 µF, vi = 10 mV: vo = -vi t/(RC).
  % Respuesta del libro: -40t mV.
  R = 25e3; C = 10e-6; vi = 10e-3;  % Ω, F, V
  RC = R * C;                       % s
  pendiente = -vi / RC;             % V/s
  printf('RC = %.6g s\n', RC);
  printf('vo(t) = %s mV\n', sprintf('$%gt$', pendiente * 1e3));
  printf('pendiente = %.6g mV/s\n', pendiente * 1e3);
  printf('vo(1 s) = %.6g mV\n', pendiente * 1e3);
end
