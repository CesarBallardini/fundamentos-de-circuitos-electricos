function ejemplo_5_1()
  % Ejemplo 5.1 (Alexander y Sadiku, 3.ª ed., sección 5.2, pp. 178–179): inversor con el modelo de ganancia finita.
  % Modelo del 741: A = 2e5, Ri = 2 MΩ, Ro = 50 Ω; vs = 2 V. Incógnitas [v1; vo] (figura 5.6 b).
  % Respuesta del libro: vo/vs = -1.9999699, vo = -3.9999398 V, i = 0.19999 mA (v1 = 20.05 µV sin redondear).
  A = 2e5; Ri = 2e6; Ro = 50;
  vs = 2;
  M = [1/10e3 + 1/Ri + 1/20e3,  -1/20e3;           % nodo 1
       -1/20e3 + A/Ro,           1/20e3 + 1/Ro];    % nodo O
  x = M \ [vs/10e3; 0];
  v1 = x(1);
  vo = x(2);
  printf('v1 = %.6g µV\n', v1 * 1e6);
  printf('vo = %.6g V\n', vo);
  printf('vo/vs = %.6g\n', vo / vs);
  printf('i = %.6g mA\n', ((v1 - vo) / 20e3) * 1e3);
end
