function problema_6_79()
  % Problema 6.79 (Alexander y Sadiku, 3.ª ed., sección 6.6): computadora analógica de primer orden.
  % y' + 4y = f: integrador con pesos 1 (f) y 4 (w), w = -y, e inversor; R = 1/(peso C).
  C = 1e-6;   % F
  a = sprintf('f por %s y w por %s; C = 1 µF; w(0) = −1 V', ohms(1 / (1 * C)), ohms(1 / (4 * C)));
  b = sprintf('%s y %s: y = −w', ohms(1 / C), ohms(1 / C));
  printf('integrador = %s\n', a);
  printf('inversor = %s\n', b);
end

function s = ohms(r)
  % Texto de una resistencia: «1 MΩ», «500 kΩ».
  if r >= 1e6
    s = sprintf('%g MΩ', r / 1e6);
  else
    s = sprintf('%g kΩ', r / 1e3);
  end
end
