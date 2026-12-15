function ejemplo_6_2()
  % Ejemplo 6.2 (Alexander y Sadiku, 3.ª ed., sección 6.2, p. 220): la corriente de un capacitor con tensión senoidal.
  % v = 10 cos 6000t V sobre 5 µF: i = C dv/dt = -C w Vm sen 6000t.
  % Respuesta del libro: i = −0.3 sen 6000t A.
  C = 5e-6;               % F
  Vm = 10; omega = 6000;  % V, rad/s
  Im = C * omega * Vm;    % amplitud de i = C dv/dt
  printf('i(t) = %s A\n', sprintf('$-%g\\sin 6000t$', Im));
  printf('i máx = %.6g A\n', Im);
end
