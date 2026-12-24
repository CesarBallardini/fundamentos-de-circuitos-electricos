function propio_8_3()
  % Ejemplo propio 8.3 (apuntes del capítulo 8, sección 8.3): conexión de un banco de capacitores junto a otro.
  % Datos supuestos: 13.2 kV, 50 Hz, dos bancos de 6 Mvar; lazo de 20 uH y 0.05 ohm; banco 1 a Vm, banco 2 descargado.
  % Resultado de los apuntes: pico de 16.75 kA a los 50.7 us, 5.389 kV finales, 3183 J disipados, L = 176.8 uH.
  V_LL = 13.2e3;  f = 50;  Q = 6e6;  L = 20e-6;  R = 0.05;
  w = 2 * pi * f;
  Vm = sqrt(2) * V_LL / sqrt(3);
  C = Q / (w * V_LL^2);
  I_nom_pico = sqrt(2) * Q / (sqrt(3) * V_LL);
  Ceq = C / 2;
  alfa = R / (2 * L);
  omega0 = 1 / sqrt(L * Ceq);
  omega_d = sqrt(omega0^2 - alfa^2);
  Z0 = sqrt(L / Ceq);
  t_pico = atan(omega_d / alfa) / omega_d;
  i_pico = Vm / (omega_d * L) * exp(-alfa * t_pico) * sin(omega_d * t_pico);
  W0 = 0.5 * C * Vm^2;
  W_fin = 2 * 0.5 * C * (Vm / 2)^2;
  L_min = (Vm / 6e3)^2 * Ceq;
  imprimir({'Vm [kV]', Vm / 1e3; 'C [µF]', C * 1e6; 'pico nominal [A]', I_nom_pico; 'di/dt(0+) [A/µs]', Vm / L * 1e-6; ...
            'α [Np/s]', alfa; 'ω0 [rad/s]', omega0; 'f0 [Hz]', omega0 / (2 * pi); 'ζ', alfa / omega0; 'Z0 [Ω]', Z0; ...
            'Vm/Z0 [kA]', Vm / Z0 / 1e3; 'i pico [kA]', i_pico / 1e3; 't del pico [µs]', t_pico * 1e6; ...
            'tensión final [kV]', Vm / 2 / 1e3; 'energía inicial [J]', W0; 'energía disipada [J]', W0 - W_fin; ...
            'L mínima [µH]', L_min * 1e6; 'reactor [µH]', (L_min - L) * 1e6; ...
            'f con el reactor [kHz]', 1 / (2 * pi * sqrt(L_min * Ceq)) / 1e3});
end

function imprimir(r)
  % Imprime cada magnitud de la lista {clave, valor}: «nombre = valor unidad».
  for k = 1:size(r, 1)
    clave = r{k, 1};
    valor = r{k, 2};
    nombre = clave;
    unidad = '';
    j = strfind(clave, ' [');
    if ~isempty(j) && clave(end) == ']'
      nombre = clave(1:j(1) - 1);
      unidad = clave(j(1) + 2:end - 1);
    end
    if ischar(valor)
      texto = valor;
    else
      texto = strjoin(arrayfun(@(x) sprintf('%.6g', x), valor, 'UniformOutput', false), ', ');
    end
    printf('%s\n', deblank([nombre ' = ' texto ' ' unidad]));
  end
end
