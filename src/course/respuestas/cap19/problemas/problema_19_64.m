function problema_19_64()
  % Problema 19.64 (Alexander y Sadiku, 3.ª ed., sección 19.6): parámetros g y z de un inversor con un filtro RC.
  % Figura 19.111.
  % Nodos: 0 es la referencia (la línea inferior); 1 y 2, los bornes + de los puertos. 3, el nodo del capacitor; 4, la
  % entrada − del amplificador.
  elementos = {
    {'R1', 1, 3, 20e3}
    {'C1', 3, 0, 1e-6}
    {'R2', 3, 4, 10e3}
    {'O1', 2, 0, 4}   % amplificador operacional: salida 2, + a tierra, − en 4
    {'R3', 4, 2, 40e3}
  };
  puertos = [1 0; 2 0];
  s = 1j * 1000;   % s = jw
  g = parametros(elementos, puertos, {'V1', 'I2'}, {'I1', 'V2'}, s);   % salida abierta o entrada en corto
  z = parametros(elementos, puertos, {'I1', 'I2'}, {'V1', 'V2'}, s);   % 1 A en un puerto y el otro abierto
  g = limpio(g);
  z = limpio(z);
  printf('y, h = %s\n', 'no existen');
  printf('g11 = %.6g%+.6gj S\n', real(g(1)), imag(g(1)));
  printf('g12 = %.6g\n', real(g(2)));
  printf('g21 = %.6g%+.6gj\n', real(g(3)), imag(g(3)));
  printf('g22 = %.6g Ω\n', real(g(4)));
  printf('z11 = %.6g%+.6gj Ω\n', real(z(1)), imag(z(1)));
  printf('z12 = %.6g Ω\n', real(z(2)));
  printf('z21 = %.6g%+.6gj Ω\n', real(z(3)), imag(z(3)));
  printf('z22 = %.6g Ω\n', real(z(4)));
end

function m = parametros(elementos, puertos, independientes, dependientes, s)
  % Matriz de 2 x 2 de un conjunto de parámetros, por su definición, con el análisis nodal modificado: se fija
  % una variable independiente en 1 y la otra en 0, y las dos dependientes dan una columna. Variables: 'V1',
  % 'I1', 'V2', 'I2' ('-I2' y '-I1' en los de transmisión); I1 e I2 entran por el borne + de cada puerto.
  % puertos = [+ -; + -], con nodos enteros (0 es la referencia). Cada elemento es {nombre, nodo +, nodo -, ...}
  % como en SPICE: R, L, C (ohm, H, F) o Z (impedancia); G {.., c, d, g}: corriente g (Vc - Vd) de + a - por
  % dentro; E {.., c, d, k}: tensión k (Vc - Vd); F y H {.., 'Vx', k}: corriente o tensión k i(Vx), con i(Vx)
  % la corriente de + a - del amperímetro Vx (fuente de 0 V); O {nombre, salida, +, -}: amp. op. ideal. s = jw.
  n = max(puertos(:));
  propias = {};
  for k = 1:numel(elementos)
    e = elementos{k};
    switch e{1}(1)
      case {'G', 'E'}
        n = max([n, e{2:5}]);
      case 'O'
        n = max([n, e{2:4}]);
      otherwise
        n = max([n, e{2:3}]);
    end
    if any(e{1}(1) == 'VEHO')
      propias{end + 1} = e{1};
    end
  end
  propias = [propias, {'I1', 'I2'}];
  col = @(nombre) n + 1 + find(strcmp(propias, nombre));
  tam = n + 1 + numel(propias);
  a = zeros(tam);   % fila y columna 1: la referencia, que se descarta al final
  fila = n + 2;     % después de la LCK de cada nodo, la ecuación de cada corriente propia
  for k = 1:numel(elementos)
    e = elementos{k};
    p = e{2} + 1;
    q = e{3} + 1;
    switch e{1}(1)
      case {'R', 'Z'}
        y = 1 / e{4};
      case 'L'
        y = 1 / (s * e{4});
      case 'C'
        y = s * e{4};
    end
    switch e{1}(1)
      case {'R', 'Z', 'L', 'C'}
        a([p q], [p q]) = a([p q], [p q]) + [y -y; -y y];
      case 'G'
        c = [e{4} e{5}] + 1;
        a([p q], c) = a([p q], c) + e{6} * [1 -1; -1 1];
      case 'F'
        c = col(e{4});
        a([p q], c) = a([p q], c) + [e{5}; -e{5}];
      case 'O'   % la salida entrega la corriente que haga falta para que V+ = V-
        a(p, col(e{1})) = a(p, col(e{1})) + 1;
        a(fila, [q, e{4} + 1]) = a(fila, [q, e{4} + 1]) + [1 -1];
        fila = fila + 1;
      otherwise  % V, E, H: Vp - Vq = 0, k (Vc - Vd) o k i(Vx)
        c = col(e{1});
        a([p q], c) = a([p q], c) + [1; -1];
        a(fila, [p q]) = a(fila, [p q]) + [1 -1];
        if e{1}(1) == 'E'
          a(fila, [e{4} e{5}] + 1) = a(fila, [e{4} e{5}] + 1) + e{6} * [-1 1];
        elseif e{1}(1) == 'H'
          a(fila, col(e{4})) = a(fila, col(e{4})) - e{5};
        end
        fila = fila + 1;
    end
  end
  for k = 1:2   % la corriente de cada puerto entra por su borne +
    c = col(sprintf('I%d', k));
    a(puertos(k, :) + 1, c) = a(puertos(k, :) + 1, c) + [-1; 1];
  end
  a(tam - 1, :) = variable(independientes{1}, puertos, col, tam);
  a(tam, :) = variable(independientes{2}, puertos, col, tam);
  m = zeros(2);
  for j = 1:2
    b = zeros(tam - 1, 1);
    b(tam - 3 + j) = 1;
    x = [0; a(2:end, 2:end) \ b];   % V0 = 0
    m(:, j) = [variable(dependientes{1}, puertos, col, tam) * x; variable(dependientes{2}, puertos, col, tam) * x];
  end
end

function v = variable(nombre, puertos, col, tam)
  % Coeficientes que dan una variable de puerto (o su opuesta, con '-' delante).
  v = zeros(1, tam);
  k = nombre(end) - '0';
  if any(nombre == 'V')
    v(puertos(k, :) + 1) = v(puertos(k, :) + 1) + [1 -1];
  else
    v(col(sprintf('I%d', k))) = 1;
  end
  if nombre(1) == '-'
    v = -v;
  end
end

function v = limpio(m)
  % Los valores de m por filas, sin el redondeo: un valor menor que 1e-10 veces el mayor es 0, y una parte real
  % o imaginaria menor que 1e-11 veces su valor también (y + 0 quita el signo de -0).
  v = reshape(m.', 1, []);
  v(abs(v) <= 1e-10 * max(abs(v))) = 0;
  re = real(v);
  im = imag(v);
  re(abs(re) <= 1e-11 * abs(v)) = 0;
  im(abs(im) <= 1e-11 * abs(v)) = 0;
  v = complex(re + 0, im + 0);
end
