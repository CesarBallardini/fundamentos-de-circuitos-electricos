function problema_6_81()
  % Problema 6.81 (Alexander y Sadiku, 3.ª ed., sección 6.6): computadora analógica para un oscilador forzado.
  % v'' + 5v = -2f: integrador A con pesos 2 (f) y 5 (v), integrador B e inversor; R = 1/(peso C).
  C = 1e-6;   % F
  a = sprintf('f por %s y v por %s; C = 1 µF: da v''', ohms(1 / (2 * C)), ohms(1 / (5 * C)));
  b = sprintf('v'' por %s; C = 1 µF: da −v', ohms(1 / C));
  c = sprintf('%s y %s: da v', ohms(1 / C), ohms(1 / C));
  printf('integrador A = %s\n', a);
  printf('integrador B = %s\n', b);
  printf('inversor = %s\n', c);
end

function s = ohms(r)
  % Texto de una resistencia: «1 MΩ», «500 kΩ».
  if r >= 1e6
    s = sprintf('%g MΩ', r / 1e6);
  else
    s = sprintf('%g kΩ', r / 1e3);
  end
end
