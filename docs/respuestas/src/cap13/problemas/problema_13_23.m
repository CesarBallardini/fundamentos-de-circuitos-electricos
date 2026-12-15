function problema_13_23()
  % Problema 13.23 (Alexander y Sadiku, 3.ª ed., sección 13.3): corrientes y energía en un instante.
  % Análisis nodal modificado a w = 10 rad/s; w = L1 i1^2/2 + L2 i2^2/2 + M i1 i2.
  omega = 10;
  elementos = {{'Vs', 's', '0', 12}
               {'L1', 's', 'm', 1j * omega * 0.5}   % punto a la izquierda (s)
               {'Zc', 'm', '0', 1 / (1j * omega * 25e-3)}
               {'L2', 'm', 'n', 1j * omega * 1}     % punto a la izquierda (m)
               {'K12', 'L1', 'L2', 1j * omega * 0.2}
               {'Z5', 'n', '0', 5}};
  [v, i] = red(elementos);
  t = 15e-3;
  i1 = real(i.L1 * exp(1j * omega * t));   % fasor de pico
  i2 = real(i.L2 * exp(1j * omega * t));
  w = 0.5 * 0.5 * i1^2 + 0.5 * 1 * i2^2 + 0.2 * i1 * i2;
  printf('i1(t) = %s A\n', senoide(i.L1, omega));
  printf('i2(t) = %s A\n', senoide(i.L2, omega));
  printf('w(15 ms) = %.6g J\n', w);
end

function [v, i] = red(elementos)
  % Análisis nodal modificado (el de SPICE) de una red de fasores. Cada elemento es una celda cuyo
  % nombre empieza con su tipo:
  %   {'Zx', p, q, z}: impedancia
  %   {'Vx', p, q, valor}: fuente de tensión, V(p) - V(q) = valor
  %   {'Lx', punto, otro, jwL}: bobina; su tensión es jwL I más la mutua de cada K
  %   {'Kx', 'La', 'Lb', jwM}: inductancia mutua entre dos bobinas
  % v.(nodo): tensión de cada nodo (la referencia '0' no está); i.(nombre): corriente de cada
  % elemento, que entra por su primer nodo.
  nombres = {};
  for k = 1:numel(elementos)
    e = elementos{k};
    switch e{1}(1)
      case 'K'
        extremos = {};
      otherwise
        extremos = e(2:3);
    end
    for m = 1:numel(extremos)
      if ~strcmp(extremos{m}, '0') && ~any(strcmp(nombres, extremos{m}))
        nombres{end + 1} = extremos{m};
      end
    end
  end
  nodos = numel(nombres);
  for k = 1:numel(elementos)
    if any(elementos{k}{1}(1) == 'VL')
      nombres{end + 1} = elementos{k}{1};
    end
  end
  A = zeros(numel(nombres));
  b = zeros(numel(nombres), 1);
  ix = @(x) find(strcmp(nombres, x));   % vacío para la referencia '0': esa fila o columna no se suma
  for k = 1:numel(elementos)
    e = elementos{k};
    switch e{1}(1)
      case 'Z'
        p = ix(e{2}); q = ix(e{3}); y = 1 / e{4};
        A(p, p) = A(p, p) + y; A(q, q) = A(q, q) + y;
        A(p, q) = A(p, q) - y; A(q, p) = A(q, p) - y;
      case 'V'
        p = ix(e{2}); q = ix(e{3}); r = ix(e{1});
        A(p, r) = A(p, r) + 1; A(q, r) = A(q, r) - 1;
        A(r, p) = A(r, p) + 1; A(r, q) = A(r, q) - 1;
        b(r) = e{4};
      case 'L'
        p = ix(e{2}); q = ix(e{3}); r = ix(e{1});
        A(p, r) = A(p, r) + 1; A(q, r) = A(q, r) - 1;
        A(r, p) = A(r, p) + 1; A(r, q) = A(r, q) - 1;
        A(r, r) = A(r, r) - e{4};
      case 'K'
        la = ix(e{2}); lb = ix(e{3});
        A(la, lb) = A(la, lb) - e{4}; A(lb, la) = A(lb, la) - e{4};
    end
  end
  x = A \ b;
  tension = @(n) sum(x(ix(n)));   % 0 en la referencia
  v = struct();
  i = struct();
  for m = 1:nodos
    v.(nombres{m}) = x(m);
  end
  for k = 1:numel(elementos)
    e = elementos{k};
    switch e{1}(1)
      case 'Z'
        i.(e{1}) = (tension(e{2}) - tension(e{3})) / e{4};
      case {'V', 'L'}
        i.(e{1}) = x(ix(e{1}));
    end
  end
end

function s = numero(x)
  % Número con 4 cifras significativas, como lo escribe la página de respuestas.
  if abs(x) < 1e-12
    s = '0';
    return
  end
  s = sprintf('%.4g', x);
  k = strfind(s, 'e');
  if ~isempty(k)
    s = sprintf('%s\\times 10^{%d}', s(1:k - 1), str2double(s(k + 1:end)));
  end
end

function s = senoide(x, omega)
  % Texto KaTeX de la función del tiempo del fasor x: A cos(wt + fase), con A y la fase (en grados) de x.
  fase = angle(x) * 180 / pi;
  if fase <= -180 + 1e-9
    fase = 180;
  end
  fase = round(fase * 1e10) / 1e10;
  argumento = [numero(omega) 't'];
  if abs(fase) > 1e-9
    signos = '+-';
    argumento = sprintf('%s %s %s^\\circ', argumento, signos((fase < 0) + 1), numero(abs(fase)));
  end
  s = sprintf('$%s\\cos(%s)$', numero(abs(x)), argumento);
end
