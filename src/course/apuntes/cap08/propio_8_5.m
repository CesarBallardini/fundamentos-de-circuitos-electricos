function propio_8_5()
  % Ejemplo propio 8.5 (apuntes del capítulo 8, sección 8.6): filtro LC de un enlace de cd ante un escalón de carga.
  % Datos supuestos: 800 V; 1 mH en paralelo con 0.5 ohm; 2 mF; la carga toma 100u(t) A.
  % Resultado de los apuntes: caída máxima 32.24 V a los 1.571 ms; 104.3 A; 70.7 V sin Rd; 26.0 V crítico.
  L = 1e-3;  Rd = 0.5;  C = 2e-3;  Io = 100;
  alfa = 1 / (2 * Rd * C);
  omega0 = 1 / sqrt(L * C);
  omega_d = sqrt(omega0^2 - alfa^2);
  t_v = atan(omega_d / alfa) / omega_d;
  caida = Io / (omega_d * C) * exp(-alfa * t_v) * sin(omega_d * t_v);
  t_i = pi / omega_d;
  Rd_c = 0.5 * sqrt(L / C);
  imprimir({'α [Np/s]', alfa; 'ω0 [rad/s]', omega0; 'ωd [rad/s]', omega_d; 'ζ', alfa / omega0; ...
            'caída máxima [V]', caida; 't de la caída máxima [ms]', t_v * 1e3; 'vo mínima [V]', 800 - caida; ...
            'i máxima [A]', Io * (1 + exp(-alfa * t_i)); 't de i máxima [ms]', t_i * 1e3; ...
            'energía en Rd [J]', 0.5 * L * Io^2; 'caída sin Rd [V]', Io * sqrt(L / C); 'Rd crítica [Ω]', Rd_c; ...
            'caída crítica [V]', Io / (C * exp(1) * omega0); 't de la caída crítica [ms]', 1 / omega0 * 1e3});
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
