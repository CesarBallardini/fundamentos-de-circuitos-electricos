function problema_6_78()
  % Problema 6.78 (Alexander y Sadiku, 3.ª ed., sección 6.6): computadora analógica de segundo orden.
  % v'' + 2v' + v = 10 sen 2t: integrador A (x = -v'), integrador B (v) e inversor; R = 1/(peso C).
  C = 1e-6;                  % F
  r1 = 1 / (1 * C); r2 = 1 / (2 * C);   % Ohm, pesos 1 y 2
  a = sprintf('entradas 10 sen 2t por %s, x por %s y −v por %s; C = 1 µF; x(0) = 0', ohms(r1), ohms(r2), ohms(r1));
  b = sprintf('entrada x por %s; C = 1 µF; salida v con v(0) = 2 V', ohms(r1));
  c = sprintf('%s y %s: da −v', ohms(r1), ohms(r1));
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
