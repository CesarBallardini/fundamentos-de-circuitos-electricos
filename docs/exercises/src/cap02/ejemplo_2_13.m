function varargout = ejemplo_2_13()
  % Ejemplo 2.13 (Alexander y Sadiku, 3.a ed., seccion 2.6): divisor de corriente y balance de potencia
  % (figura 2.44). Planteo nodal en unidades del SI: incognitas [vt; vm].
  % Respuesta del libro: vo = 180 V; la fuente entrega 5.4 W; 12 k: 1.2 W, 6 k: 0.6 W, 9 k: 3.6 W.
  A = [1/9e3 + 1/6e3, -1/6e3;            % nodo t
       -1/6e3,         1/6e3 + 1/12e3];  % nodo m
  b = [30e-3; 0];
  x = A \ b;
  vt = x(1); vm = x(2);
  i1 = vt/9e3; i2 = (vt - vm)/6e3;
  P = [vt^2/9e3, (vt - vm)^2/6e3, vm^2/12e3, vt*(-30e-3)];
  % Reduccion: 6 k + 12 k = 18 k y divisor de corriente con el de 9 k.
  i1_div = 18e3/(9e3 + 18e3)*30e-3;
  i2_div = 9e3/(9e3 + 18e3)*30e-3;
  r = struct('A', A, 'b', b, 'vo', vt, 'i1', i1, 'i2', i2, 'i1_div', i1_div, 'i2_div', i2_div, ...
             'P', P, 'sumaP', sum(P));
  if nargout > 0
    varargout{1} = r;
  else
    printf('vo = %.4f V\ni1 = %.4f mA\ni2 = %.4f mA\n', vt, 1e3*i1, 1e3*i2);
    printf('P(9k) = %.4f W\nP(6k) = %.4f W\nP(12k) = %.4f W\nP(fuente) = %.4f W\n', P);
    printf('Suma de potencias absorbidas: %.2e W\n', r.sumaP);
  end
end

%!test
%! r = ejemplo_2_13();
%! assert(r.vo, 180, 1e-9);
%! assert(r.P, [3.6, 0.6, 1.2, -5.4], 1e-9);
%! assert([r.i1_div, r.i2_div], [r.i1, r.i2], 1e-12);
%! assert(r.sumaP, 0, 1e-9);
