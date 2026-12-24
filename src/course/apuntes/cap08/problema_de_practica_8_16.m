function problema_de_practica_8_16()
  % Problema de práctica 8.16 (Alexander y Sadiku, 3.ª ed., sección 8.11, p. 355): el capacitor del encendido.
  % 12 V, 4 ohm, 1 uF (vC) con un interruptor que se abre en t = 0, y 8 mH.
  % Respuesta del libro: vC(t) = 12 - 12e^(-250t) cos 11 180t + 267.7e^(-250t) sen 11 180t V.
  Vs = 12;  R = 4;  C = 1e-6;  L = 8e-3;
  i0 = Vs / R;  vc0 = 0;  vc_inf = Vs;
  dvc0 = i0 / C;
  alfa = R / (2 * L);
  omega0 = 1 / sqrt(L * C);
  omega_d = sqrt(omega0^2 - alfa^2);
  [a, b] = coeficientes(alfa, omega0, vc0 - vc_inf, dvc0);
  imprimir({'dvC/dt(0+) [V/s]', dvc0; 'α [Np/s]', alfa; 'ωd [rad/s]', omega_d; 'A [V]', a; 'B [V]', b; ...
            'vC(50 µs) [V]', vc_inf + valor(alfa, omega0, a, b, 50e-6); ...
            'vC(100 µs) [V]', vc_inf + valor(alfa, omega0, a, b, 100e-6)});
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

function [c1, c2] = coeficientes(alfa, omega0, x0, dx0)
  % Coeficientes de x(t) - x(inf), con x0 y dx0 su valor y su derivada en 0+.
  % Sobreamortiguado: A1 e^(s1 t) + A2 e^(s2 t), con s1 la raíz lenta; crítico: (A1 + A2 t) e^(-alfa t);
  % subamortiguado: (B1 cos(wd t) + B2 sin(wd t)) e^(-alfa t).
  if abs(alfa - omega0) <= 1e-9 * omega0
    c1 = x0;
    c2 = dx0 + alfa * x0;
  elseif alfa > omega0
    raiz = sqrt(alfa^2 - omega0^2);
    s1 = -alfa + raiz;
    s2 = -alfa - raiz;
    c1 = (dx0 - s2 * x0) / (s1 - s2);
    c2 = x0 - c1;
  else
    omega_d = sqrt(omega0^2 - alfa^2);
    c1 = x0;
    c2 = (dx0 + alfa * x0) / omega_d;
  end
end

function x = valor(alfa, omega0, c1, c2, t)
  % x(t) - x(inf) con los coeficientes de coeficientes(), en el instante t.
  if abs(alfa - omega0) <= 1e-9 * omega0
    x = (c1 + c2 * t) .* exp(-alfa * t);
  elseif alfa > omega0
    raiz = sqrt(alfa^2 - omega0^2);
    x = c1 * exp((-alfa + raiz) * t) + c2 * exp((-alfa - raiz) * t);
  else
    omega_d = sqrt(omega0^2 - alfa^2);
    x = exp(-alfa * t) .* (c1 * cos(omega_d * t) + c2 * sin(omega_d * t));
  end
end
