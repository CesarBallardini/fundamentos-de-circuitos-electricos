function problema_14_72()
  % Problema 14.72 (Alexander y Sadiku, 3.ª ed., sección 14.9): escalar 4 mH y 20 µF a 1 H y 2 F.
  % KmKf = 20e-6/2 y Km/Kf = 1/4e-3: Km = √(producto·cociente), Kf = producto/Km.
  producto = 20e-6 / 2;   % KmKf
  cociente = 1 / 4e-3;    % Km/Kf
  Km = sqrt(producto * cociente);
  printf('Km = %.6g\n', Km);
  printf('Kf = %.6g\n', producto / Km);
end
