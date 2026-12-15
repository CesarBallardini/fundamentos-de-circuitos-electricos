function ejemplo_8_16()
  % Ejemplo 8.16 (Alexander y Sadiku, 3.ª ed., sección 8.11, pp. 353–355): sistema de encendido de un automóvil.
  % 12 V, 4 ohm, 1 uF en paralelo con el interruptor, 8 mH. Pico de vL donde el seno vale 1.
  % Respuesta del libro: i(0) = 3 A; alfa = 250, omega0 = 11 180 rad/s; A = 3, B = 0.0671; vL(t0) = -259 V en 140.5 us.
  Vs = 12;  R = 4;  C = 1e-6;  L = 8e-3;
  i0 = Vs / R;  vc0 = 0;
  di0 = (Vs - R * i0 - vc0) / L;
  alfa = R / (2 * L);
  omega0 = 1 / sqrt(L * C);
  omega_d = sqrt(omega0^2 - alfa^2);
  a = i0;
  b = (di0 + alfa * i0) / omega_d;
  t0 = pi / (2 * omega_d);
  vl_t0 = -L * (alfa * b + omega_d * a) * exp(-alfa * t0) * sin(omega_d * t0);
  imprimir({'i(0) [A]', i0; 'vC(0) [V]', vc0; 'di/dt(0+) [A/s]', di0; 'i(∞) [A]', 0; 'vC(∞) [V]', Vs; ...
            'α [Np/s]', alfa; 'ω0 [rad/s]', omega0; 'A [A]', a; 'B [A]', b; 't0 [µs]', t0 * 1e6; ...
            'vL(t0) [V]', vl_t0});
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
