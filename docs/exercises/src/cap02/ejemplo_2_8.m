function varargout = ejemplo_2_8()
  % Ejemplo 2.8 (Alexander y Sadiku, 3.a ed., seccion 2.4): ley de Ohm y leyes de Kirchhoff (figura 2.27).
  % Planteo por lazos: incognitas [iA; iB]; i1 = iA, i2 = iA - iB, i3 = iB.
  % Respuesta del libro: i1 = 3 A, i2 = 2 A, i3 = 1 A, v1 = 24 V, v2 = v3 = 6 V.
  A = [8 + 3, -3;       % lazo 1: -30 + 8 iA + 3 (iA - iB) = 0
       -3,     3 + 6];  % lazo 2: 3 (iB - iA) + 6 iB = 0
  b = [30; 0];
  x = A \ b;
  i1 = x(1); i2 = x(1) - x(2); i3 = x(2);
  P = [8*i1^2, 3*i2^2, 6*i3^2, 30*(-i1)];
  r = struct('A', A, 'b', b, 'i1', i1, 'i2', i2, 'i3', i3, ...
             'v1', 8*i1, 'v2', 3*i2, 'v3', 6*i3, 'P', P, 'sumaP', sum(P));
  if nargout > 0
    varargout{1} = r;
  else
    printf('i1 = %.4f A\ni2 = %.4f A\ni3 = %.4f A\n', i1, i2, i3);
    printf('v1 = %.4f V\nv2 = %.4f V\nv3 = %.4f V\n', r.v1, r.v2, r.v3);
    printf('Suma de potencias absorbidas: %.2e W\n', r.sumaP);
  end
end

%!test
%! r = ejemplo_2_8();
%! assert([r.i1, r.i2, r.i3], [3, 2, 1], 1e-12);
%! assert([r.v1, r.v2, r.v3], [24, 6, 6], 1e-12);
%! assert(r.sumaP, 0, 1e-9);
