function problema_de_practica_6_8()
  % Problema de práctica 6.8 (Alexander y Sadiku, 3.ª ed., sección 6.4, p. 229): tensión y energía de un inductor.
  % i = 20 cos 100t mA en 1 mH: v = -L w Im sen 100t y w = L Im^2 cos^2(100t)/2.
  % Respuesta del libro: -2 sen 100t mV, 0.2 cos^2 100t µJ.
  L = 1e-3;                     % H
  Im = 20e-3; omega = 100;      % A, rad/s
  Vm = L * omega * Im;          % V, amplitud de la tensión
  Wm = 0.5 * L * Im^2;          % J, energía máxima
  printf('v(t) = %s mV\n', sprintf('$-%g\\sin 100t$', Vm * 1e3));
  printf('w(t) = %s µJ\n', sprintf('$%g\\cos^2 100t$', Wm * 1e6));
  printf('v mín = %.6g mV\n', -Vm * 1e3);
  printf('w máx = %.6g µJ\n', Wm * 1e6);
end
