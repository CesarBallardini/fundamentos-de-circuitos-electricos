function problema_de_practica_8_1()
  % Problema de práctica 8.1 (Alexander y Sadiku, 3.ª ed., sección 8.2, p. 316): valores iniciales y finales.
  % 24 V, 0.4 H (i), 10 ohm que el interruptor cortocircuita en t = 0, 2 ohm y 1/20 F (v) en paralelo.
  % Respuesta del libro: a) 2 A, 4 V; b) 50 A/s, 0 V/s; c) 12 A, 24 V.
  Vs = 24;  R10 = 10;  R2 = 2;  L = 0.4;  C = 1 / 20;
  i0 = Vs / (R10 + R2);
  v0 = R2 * i0;
  dv0 = (i0 - v0 / R2) / C;
  di0 = (Vs - v0) / L;
  i_inf = Vs / R2;
  v_inf = Vs;
  alfa = 1 / (2 * R2 * C);
  omega0 = 1 / sqrt(L * C);
  [c1, c2] = coeficientes(alfa, omega0, v0 - v_inf, dv0);
  imprimir({'i(0+) [A]', i0; 'v(0+) [V]', v0; 'di/dt(0+) [A/s]', di0; 'dv/dt(0+) [V/s]', dv0; ...
            'i(∞) [A]', i_inf; 'v(∞) [V]', v_inf; 'α [Np/s]', alfa; 'ω0 [rad/s]', omega0; ...
            'v(0.2 s) [V]', v_inf + valor(alfa, omega0, c1, c2, 0.2)});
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
