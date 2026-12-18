function ejemplo_6_5()
  % Ejemplo 6.5 (Alexander y Sadiku, 3.ª ed., sección 6.2, p. 222): tensiones y energías de dos capacitores en cd.
  % En cd los capacitores se abren: i = 6 mA * 3/(3 + 2 + 4) por la rama 2 kOhm + 4 kOhm (figura 6.12).
  % Respuesta del libro: v1 = 4 V, v2 = 8 V, w1 = 16 mJ y w2 = 128 mJ.
  Is = 6e-3;                         % A
  i = Is * 3e3 / (3e3 + 2e3 + 4e3);  % divisor de corriente
  v1 = 2e3 * i;                      % sobre el capacitor de 2 mF
  v2 = 4e3 * i;                      % sobre el de 4 mF
  printf('v1 = %.6g V\n', v1);
  printf('v2 = %.6g V\n', v2);
  printf('w1 = %.6g mJ\n', 0.5 * 2e-3 * v1^2 * 1e3);
  printf('w2 = %.6g mJ\n', 0.5 * 4e-3 * v2^2 * 1e3);
end
