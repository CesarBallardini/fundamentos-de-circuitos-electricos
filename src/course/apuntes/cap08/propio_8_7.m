function propio_8_7()
  % Ejemplo propio 8.7 (apuntes del capítulo 8, sección 8.7): tensión transitoria de restablecimiento (TTR).
  % Datos supuestos: 13.2 kV, 50 Hz, 250 MVA (Ls = 2.2185 mH); 20 nF y 1000 ohm a tierra del lado de la barra.
  % Resultado de los apuntes: 17.12 kV (1.588 Vm) a los 21.2 us; 1.123 con 300 ohm; 1.840 con 3000 ohm; 2 sin R.
  V_LL = 13.2e3;  f = 50;  Scc = 250e6;  C = 20e-9;  R = 1000;
  w = 2 * pi * f;
  Vm = sqrt(2) * V_LL / sqrt(3);
  Ls = V_LL^2 / Scc / w;
  alfa = 1 / (2 * R * C);
  omega0 = 1 / sqrt(Ls * C);
  [factor, t] = pico(R, Ls, C);
  r = {'falla [kA]', Vm / (w * Ls) / 1e3; 'α [Np/s]', alfa; 'ω0 [rad/s]', omega0; ...
       'f0 [kHz]', omega0 / (2 * pi) / 1e3; 'ζ', alfa / omega0; 'ωd [rad/s]', sqrt(omega0^2 - alfa^2); ...
       'v máxima [kV]', Vm * factor / 1e3; 'factor de amplitud', factor; 't del pico [µs]', t * 1e6; ...
       'velocidad media [kV/µs]', Vm * factor / t * 1e-9};
  for Rk = [300, 3000, Inf]
    if isinf(Rk)
      nombre = 'sin R';
    else
      nombre = sprintf('con R = %g Ω', Rk);
    end
    [factor, t] = pico(Rk, Ls, C);
    r(end + 1, :) = {['factor ' nombre], factor};
    r(end + 1, :) = {['t del pico ' nombre ' [µs]'], t * 1e6};
  end
  imprimir(r);
end

function [factor, t] = pico(R, Ls, C)
  % Factor de amplitud y tiempo al pico (s) de la TTR con R, Ls y C en paralelo (R = Inf: sin amortiguar).
  if isinf(R)
    alfa = 0;
  else
    alfa = 1 / (2 * R * C);
  end
  omega_d = sqrt(1 / (Ls * C) - alfa^2);
  t = pi / omega_d;
  factor = 1 + exp(-alfa * t);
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
